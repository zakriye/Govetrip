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

function apiBase(): string
{
    $base = getenv('GVT_TP_API_BASE');
    return is_string($base) && $base !== '' ? rtrim($base, '/') : 'https://api.travelpayouts.com';
}

$origin = strtoupper($_GET['origin'] ?? '');
$dest = strtoupper($_GET['destination'] ?? '');
$month = $_GET['month'] ?? '';
$currency = strtolower($_GET['currency'] ?? 'eur');
if (!preg_match('/^[A-Z]{3}$/', $origin) || !preg_match('/^[A-Z]{3}$/', $dest) || !preg_match('/^\d{4}-\d{2}$/', $month) || !preg_match('/^[a-z]{3}$/', $currency)) {
    http_response_code(400);
    echo json_encode(['success' => false, 'error' => 'bad_request']);
    exit;
}
$token = travelpayoutsToken();
if ($token === '') {
    http_response_code(503);
    echo json_encode(['success' => false, 'error' => 'configuration_missing']);
    exit;
}
// Aviasales has no market for Finland, Sweden, Norway, Denmark and the Baltics, so data for those origins falls back to the
// Russian market. The US market (aviasales.com, English) holds the searches those travellers make, so it is queried as well.
$marketParam = strtolower($_GET['market'] ?? '');
$markets = preg_match('/^[a-z]{2}$/', $marketParam) ? [$marketParam] : ['', 'us'];
// Prices found through our own marker are very few for a small site, so ask for all prices (own=1 restores the old behaviour).
$onlyOwn = ($_GET['own'] ?? '') === '1' ? 'true' : 'false';
$marketKey = implode('-', array_map(fn($m) => $m === '' ? 'auto' : $m, $markets));
$cache = sys_get_temp_dir() . "/govetrip_v2_{$origin}_{$dest}_{$month}_{$currency}_" . ($onlyOwn === 'true' ? 'own' : 'all') . '_' . $marketKey . '.json';
if (is_file($cache) && time() - filemtime($cache) < 1800) {
    $cached = file_get_contents($cache);
    $cachedData = is_string($cached) ? json_decode($cached, true) : null;
    if (is_array($cachedData) && !empty($cachedData['success']) && isset($cachedData['days']) && is_array($cachedData['days'])) {
        echo $cached;
        exit;
    }
}
$mh = curl_multi_init();
$handles = [];
foreach ($markets as $market) {
    $params = [
        'currency' => $currency, 'show_to_affiliates' => $onlyOwn, 'origin' => $origin,
        'destination' => $dest, 'month' => $month . '-01', 'limit' => 31,
    ];
    if ($market !== '') {
        $params['market'] = $market;
    }
    $ch = curl_init(apiBase() . '/v2/prices/month-matrix?' . http_build_query($params));
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 5,
        CURLOPT_TIMEOUT => 15,
        CURLOPT_ENCODING => '',
        CURLOPT_HTTPHEADER => ['X-Access-Token: ' . $token],
    ]);
    curl_multi_add_handle($mh, $ch);
    $handles[$market === '' ? 'auto' : $market] = $ch;
}
do {
    $status = curl_multi_exec($mh, $running);
    if ($running) {
        curl_multi_select($mh, 1.0);
    }
} while ($running && $status === CURLM_OK);
$days = [];
$sources = [];
$failed = 0;
foreach ($handles as $label => $ch) {
    $body = curl_multi_getcontent($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    $curlError = curl_error($ch);
    curl_multi_remove_handle($mh, $ch);
    curl_close($ch);
    $data = is_string($body) && $code === 200 ? json_decode($body, true) : null;
    if (!is_array($data) || empty($data['success']) || !isset($data['data']) || !is_array($data['data'])) {
        $failed++;
        error_log('Travelpayouts month-matrix (' . $label . ') failed: HTTP ' . $code . ' ' . $curlError);
        continue;
    }
    $sources[$label] = count($data['data']);
    foreach ($data['data'] as $row) {
        if (!is_array($row)) {
            continue;
        }
        $date = $row['depart_date'] ?? '';
        $price = $row['value'] ?? null;
        if ($date && is_numeric($price) && (!isset($days[$date]) || $price < $days[$date])) {
            $days[$date] = (float) $price;
        }
    }
}
curl_multi_close($mh);
if ($failed === count($handles)) {
    http_response_code(502);
    echo json_encode(['success' => false, 'error' => 'upstream']);
    exit;
}
$out = json_encode(['success' => true, 'currency' => $currency, 'days' => (object)$days, 'sources' => (object)$sources]);
if ($out === false) {
    http_response_code(500);
    echo json_encode(['success' => false, 'error' => 'response_encoding']);
    exit;
}
file_put_contents($cache, $out, LOCK_EX);
echo $out;