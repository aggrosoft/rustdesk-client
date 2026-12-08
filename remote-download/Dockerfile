FROM nginx:stable-alpine
COPY remote-download/nginx.conf /etc/nginx/conf.d/default.conf
COPY remote-download/index.html remote-download/style.css remote-download/availability.js /usr/share/nginx/html/
COPY branding/aggrosoft-logo.png /usr/share/nginx/html/aggrosoft-logo.png
RUN mkdir -p /srv/downloads
EXPOSE 80
