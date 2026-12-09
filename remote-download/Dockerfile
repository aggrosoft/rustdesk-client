# syntax=docker/dockerfile:1
FROM nginx:stable-alpine
# rustdesk-version: 1.5.4
ADD --checksum=sha256:9661a978cf138453dfffd6db3140fd5a8775a66c98bc676d247db576388673e0 --chmod=0644 https://github.com/rustdesk/rustdesk/releases/download/1.5.4/rustdesk-1.5.4-x86_64.exe /usr/share/nginx/html/download/rustdesk.exe
COPY remote-download/nginx.conf /etc/nginx/conf.d/default.conf
COPY remote-download/index.html remote-download/style.css remote-download/aggrosoft-logo.png /usr/share/nginx/html/
EXPOSE 80
