from pathlib import Path


def test_baseline_nginx_config_has_large_and_small_upstreams():
    text = Path("ansible/playbooks/files/nginx/301-inference-proxy.conf").read_text()

    assert "upstream model-small" in text
    assert "upstream model-large" in text
    assert "proxy_set_header X-Forwarded-For" in text
