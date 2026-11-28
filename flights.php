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

function fetchMany(string $token, array $queries): array
{
    $mh = curl_multi_init();
    $handles = [];
    foreach ($queries as $i => $query) {
        $ch = curl_init('https://api.travelpayouts.com/aviasales/v3/prices_for_dates?' . http_build_query($query));
        curl_setopt_array($ch, [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_CONNECTTIMEOUT => 5,
            CURLOPT_TIMEOUT => 7,
            CURLOPT_ENCODING => '',
            CURLOPT_HTTPHEADER => ['X-Access-Token: ' . $token],
        ]);
        curl_multi_add_handle($mh, $ch);
        $handles[$i] = $ch;
    }
    do {
        $status = curl_multi_exec($mh, $running);
        if ($running) {
            curl_multi_select($mh, 1.0);
        }
    } while ($running && $status === CURLM_OK);
    $results = [];
    foreach ($handles as $i => $ch) {
        $body = curl_multi_getcontent($ch);
        $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
        curl_multi_remove_handle($mh, $ch);
        curl_close($ch);
        $data = $code === 200 ? json_decode((string) $body, true) : null;
        $results[$i] = (is_array($data) && !empty($data['success']) && isset($data['data']) && is_array($data['data'])) ? $data['data'] : null;
    }
    curl_multi_close($mh);
    return $results;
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
$month = substr($departure, 0, 7);
$nextMonth = date('Y-m', strtotime($month . '-01 +1 month'));
$retMonth = $return !== '' ? substr($return, 0, 7) : '';
$queries = [$base + ['departure_at' => $departure] + ($return !== '' ? ['return_at' => $return] : [])];
if (strlen($departure) === 10) {
    $queries[] = $base + ['departure_at' => $month] + ($retMonth !== '' ? ['return_at' => $retMonth] : []);
}
$queries[] = $base + ['departure_at' => $month];
$queries[] = $base + ['departure_at' => $nextMonth];
$results = fetchMany($token, $queries);
if (count(array_filter($results, fn($r) => $r !== null)) === 0) {
    fail(502, 'upstream');
}
$rows = [];
$seen = [];
foreach ($results as $set) {
    foreach ($set ?? [] as $row) {
        if (!is_array($row)) {
            continue;
        }
        $key = ($row['departure_at'] ?? '') . '|' . ($row['return_at'] ?? '') . '|' . ($row['airline'] ?? '') . '|' . ($row['flight_number'] ?? '') . '|' . ($row['price'] ?? '');
        if (isset($seen[$key])) {
            continue;
        }
        $seen[$key] = true;
        $rows[] = $row;
    }
}
usort($rows, fn($x, $y) => ($x['price'] ?? 0) <=> ($y['price'] ?? 0));
$rows = array_slice($rows, 0, 250);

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
