<?php
// Glykéa — « Me prévenir de l'ouverture » sign-ups.
// Stores e-mail + date in a CSV kept OUTSIDE the public web folder, and alerts contact@glykea.com.
header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

function out($ok, $code = 200) { http_response_code($code); echo json_encode(['ok' => $ok]); exit; }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(false, 405);
if (!empty($_POST['website'])) out(true);               // honeypot: bots get a fake success

$email = trim((string)($_POST['email'] ?? ''));
if (strlen($email) > 254 || !filter_var($email, FILTER_VALIDATE_EMAIL)) out(false, 422);
$product = preg_replace('/[^a-z0-9-]/', '', strtolower((string)($_POST['product'] ?? 'ouverture')));
$product = substr($product, 0, 20);

$dir = dirname(__DIR__) . '/glykea-data';                 // one level above public_html
if (!is_dir($dir) && !mkdir($dir, 0700, true)) out(false, 500);
$file = $dir . '/notify.csv';

// flood guard: at most 5 sign-ups per IP per hour
$ipHash = hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . 'glk');
$rate = $dir . '/rate-' . substr($ipHash, 0, 16);
$now = time(); $hits = [];
if (is_file($rate)) $hits = array_filter(array_map('intval', explode(',', (string)file_get_contents($rate))), fn($t) => $t > $now - 3600);
if (count($hits) >= 5) out(false, 429);
$hits[] = $now; file_put_contents($rate, implode(',', $hits), LOCK_EX);

$lower = strtolower($email);
if (is_file($file) && strpos(strtolower((string)file_get_contents($file)), ',' . $lower . ',') !== false) out(true);

$fh = fopen($file, 'ab'); if (!$fh) out(false, 500);
flock($fh, LOCK_EX);
if (filesize($file) === 0) fwrite($fh, "date,email,objet\n");
fputcsv($fh, [gmdate('Y-m-d H:i'), $email, $product]);
flock($fh, LOCK_UN); fclose($fh);

@mail('contact@glykea.com', 'Glykéa : nouvelle inscription « Me prévenir »',
      "Nouvelle inscription : $email ($product)\n", "From: Glykéa <contact@glykea.com>\r\nContent-Type: text/plain; charset=utf-8");
out(true);
