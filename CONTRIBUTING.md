# Contributing

Thanks for helping keep this DoH (DNS over HTTPS) provider list accurate.

## Adding a provider

1. Append the provider's DoH endpoint URL to `DoH provider URLs.txt`, one URL
   per line. Use the full HTTPS endpoint, for example
   `https://dns.example.com/dns-query`.
2. Check the list first so the same endpoint is not added twice.
3. Verify the endpoint answers a DNS JSON query before opening a pull request:

   ```bash
   curl -s -H 'Accept: application/dns-json' \
     'https://dns.example.com/dns-query?name=example.com&type=A'
   ```

   A working provider returns JSON containing an `Answer` section.

Please do not edit the provider table in `README.md` by hand. The README is
regenerated from `DoH provider URLs.txt` by the checker script, and a
scheduled GitHub Actions workflow refreshes the working/not-working status
every month.

## Running the status checker locally

```bash
pip install -r requirements.txt
python check_doh.py
```

The script downloads the provider list, checks every endpoint concurrently,
and rewrites `README.md` with the current status of each server.
