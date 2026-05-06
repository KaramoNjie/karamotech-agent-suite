# Dork Library

## Google Dorks

### Sensitive File Exposure
```
site:target.com filetype:env
site:target.com filetype:sql
site:target.com filetype:log
site:target.com filetype:bak OR filetype:backup
site:target.com filetype:conf OR filetype:config
site:target.com filetype:xlsx OR filetype:csv "password" OR "credentials"
site:target.com inurl:".git"
site:target.com inurl:"phpinfo.php"
site:target.com inurl:"/admin" OR inurl:"/administrator"
```

### Sensitive Content
```
site:target.com "Index of /"
site:target.com "internal use only"
site:target.com "confidential"
site:target.com intitle:"dashboard" OR intitle:"admin panel"
site:target.com inurl:"/api/" intitle:"swagger" OR intitle:"api documentation"
```

### Login / Auth Pages
```
site:target.com inurl:login OR inurl:signin OR inurl:auth
site:target.com inurl:reset_password OR inurl:forgot_password
site:target.com inurl:admin OR inurl:administrator OR inurl:wp-admin
```

## GitHub Dorks

```bash
# Search via gh CLI
gh search code "target.com password" --limit 100
gh search code "target.com api_key" --limit 100
gh search code "target.com secret" --limit 100
gh search code "org:targetorg .env" --limit 100
gh search code "org:targetorg private_key" --limit 100
gh search code "org:targetorg db_password" --limit 100
gh search code "org:targetorg AWS_SECRET_ACCESS_KEY"
gh search code "org:targetorg HEROKU_API_KEY"
```

## Shodan Dorks

```
org:"Target Corporation"
ssl.cert.subject.cn:"target.com"
hostname:"target.com" port:22
http.title:"Target Admin"
http.favicon.hash:-1028580042          # example hash
vuln:CVE-2021-44228                    # Log4Shell exposed
product:"Apache Tomcat" org:"Target"
"default password" country:"US"
port:11434                             # Exposed Ollama instances
port:2375                              # Exposed Docker daemon
port:8500                              # Exposed Consul
port:9200 country:"US"                 # Exposed Elasticsearch
```

## Censys Dorks

```
services.http.response.html_title:"Target Corp Admin"
services.tls.certificates.leaf_data.subject.common_name:"target.com"
autonomous_system.name:"Target Corp"
```
