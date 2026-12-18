# Pulse URL

[English](README.md) · Kurmancî

Amûreke CLIyê ji bo kontrolkirina ka URL zindî ne an na.

## Destpêka bilez

```bash
pip install -e .

pulse_url check https://example.com
```

## Bikaranîn

```bash
# Single or multiple URL check
pulse_url check https://example.com
pulse_url check https://a.com https://b.com

# Read from file
pulse_url check --file urls.txt

# Read from stdin
cat urls.txt | pulse_url check

# Continuous monitoring
pulse_url check https://example.com --watch
pulse_url check https://example.com --watch --interval 10s

# Authentication with Bearer token
pulse_url check https://example.com --token <TOKEN>
```

## Vebijark

| Flag | Kurt | Danasîn | Standard |
|------|-------|-------------|---------|
| `--file` | `-f` | URLyan ji pelekî bixwîne (her rêzekê yek) | -- |
| `--watch` | `-w` | Moda çavdêriya berdewam çalak bike | off |
| `--interval` | `-i` | Navbera çavdêriyê (`10s`, `2m`, `1h`) | `30s` |
| `--token` | `-t` | Wekî headerê `Authorization: Bearer` tê şandin | -- |
| `--timeout` | | Timeouta daxwaza HTTPê | `5s` |

## Deran

```
[OK]   https://example.com -- 200 OK (143ms)
[FAIL] https://bad.example  -- UNREACHABLE (timeout after 5s)
```

## Kodên rewşê

| Bersiva HTTPê | Encam |
|---|---|
| `2xx` | `[OK]`: zindî |
| `3xx` / `4xx` / `5xx` | `[FAIL]`: koda HTTPê tê nîşandan |
| Çewtiya girêdanê / timeout | `[FAIL]`: nayê gihîştin |

Heke URLyek bi ser nekeve, bi koda `1` derdikeve.

## Docker

```bash
# Build image
docker build -t pulse_url .

# Single check
docker run --rm pulse_url check https://example.com

# With file mount
docker run --rm -v ./urls.txt:/app/urls.txt pulse_url check --file /app/urls.txt

# Continuous monitoring
docker run --rm pulse_url check https://example.com --watch --interval 10s
```
