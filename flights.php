<?php
header('Content-Type: application/json; charset=utf-8');

function travelpayoutsToken(): string
{
    $environmentToken = getenv('TRAVELPAYOUTS_API_TOKEN');
    if (is_string($environmentToken) && trim($environmentToken) !== '') {
        return trim($environmentToken);
    }
    foreach (['api-config.local.php', 'api-config.php'] as $file) {
        $path = __DIR__ . '/' . $file;
        if (!is_file($path)) {
            continue;
        }
        $config = require $path;
        if (is_array($config) && isset($config['travelpayouts_token']) && is_string($config['travelpayouts_token'])) {
            $token = trim($config['travelpayouts_token']);
            if ($token !== '') {
                return $token;
            }
        }
    }
    return '';
}

function fail(int $status, string $error): void
{
    http_response_code($status);
    echo json_encode(['success' => false, 'error' => $error]);
    exit;
}

function fetchTickets(string $token, array $query): ?array
{
    $ch = curl_init('https://api.travelpayouts.com/aviasales/v3/prices_for_dates?' . http_build_query($query));
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 5,
        CURLOPT_TIMEOUT => 15,
        CURLOPT_ENCODING => '',
        CURLOPT_HTTPHEADER => ['X-Access-Token: ' . $token],
    ]);
    $body = curl_exec($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    if ($body === false || $code !== 200) {
        return null;
    }
    $data = json_decode($body, true);
    if (!is_array($data) || empty($data['success']) || !isset($data['data']) || !is_array($data['data'])) {
        return null;
    }
    return $data['data'];
}

$origin = strtoupper($_GET['origin'] ?? '');
$dest = strtoupper($_GET['destination'] ?? '');
$departure = $_GET['departure'] ?? '';
$return = $_GET['return'] ?? '';
$currency = strtolower($_GET['currency'] ?? 'eur');
if (!preg_match('/^[A-Z]{3}$/', $origin) || !preg_match('/^[A-Z]{3}$/', $dest) || !preg_match('/^[a-z]{3}$/', $currency)
    || !preg_match('/^\d{4}-\d{2}(-\d{2})?$/', $departure) || ($return !== '' && !preg_match('/^\d{4}-\d{2}(-\d{2})?$/', $return))) {
    fail(400, 'bad_request');
}
$token = travelpayoutsToken();
if ($token === '') {
    fail(503, 'configuration_missing');
}

$cache = sys_get_temp_dir() . '/govetrip_fl_' . md5($origin . $dest . $departure . $return . $currency) . '.json';
if (is_file($cache) && time() - filemtime($cache) < 900) {
    $cached = file_get_contents($cache);
    if (is_string($cached) && $cached !== '') {
        echo $cached;
        exit;
    }
}

$base = [
    'origin' => $origin, 'destination' => $dest, 'currency' => $currency,
    'sorting' => 'price', 'limit' => 100, 'unique' => 'false', 'one_way' => $return === '' ? 'true' : 'false',
];
$rows = fetchTickets($token, $base + ['departure_at' => $departure] + ($return !== '' ? ['return_at' => $return] : []));
if ($rows === null) {
    fail(502, 'upstream');
}
if (count($rows) === 0 && strlen($departure) === 10) {
    $rows = fetchTickets($token, $base + ['departure_at' => substr($departure, 0, 7)]);
    if ($rows === null) {
        fail(502, 'upstream');
    }
}

$tickets = [];
foreach ($rows as $row) {
    if (!is_array($row) || !isset($row['price']) || !is_numeric($row['price']) || empty($row['departure_at'])) {
        continue;
    }
    $tickets[] = [
        'price' => (float) $row['price'],
        'airline' => (string) ($row['airline'] ?? ''),
        'flight' => (string) ($row['flight_number'] ?? ''),
        'departure' => (string) $row['departure_at'],
        'return' => (string) ($row['return_at'] ?? ''),
        'transfers' => (int) ($row['transfers'] ?? 0),
        'returnTransfers' => (int) ($row['return_transfers'] ?? 0),
        'durationTo' => (int) ($row['duration_to'] ?? ($row['duration'] ?? 0)),
        'durationBack' => (int) ($row['duration_back'] ?? 0),
        'originAirport' => (string) ($row['origin_airport'] ?? $origin),
        'destinationAirport' => (string) ($row['destination_airport'] ?? $dest),
    ];
}
$out = json_encode(['success' => true, 'currency' => $currency, 'tickets' => $tickets]);
if ($out === false) {
    fail(500, 'response_encoding');
}
if (count($tickets) > 0) {
    @file_put_contents($cache, $out);
}
echo $out;
