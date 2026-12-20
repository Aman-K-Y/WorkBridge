# ============================================
# WorkBridge - PHP Frontend Dockerfile
# Runs the PHP frontend on Apache, connecting
# to the Flask backend API via internal Docker network.
# ============================================

FROM php:8.2-apache

# Enable Apache modules needed
RUN a2enmod rewrite headers

# Install PHP extensions needed for cURL API calls and sessions
RUN apt-get update && apt-get install -y \
    libcurl4-openssl-dev \
    && docker-php-ext-install curl \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Set Apache DocumentRoot to /var/www/html (default)
# Copy frontend files into the web root
COPY . /var/www/html/

# Create upload directories with proper permissions
RUN mkdir -p /var/www/html/uploads/avatars /var/www/html/uploads/resumes \
    && chown -R www-data:www-data /var/www/html/uploads \
    && chmod -R 755 /var/www/html/uploads

# Set proper ownership for the entire web directory
RUN chown -R www-data:www-data /var/www/html

# Apache config: allow .htaccess overrides
RUN sed -i '/<Directory \/var\/www\/>/,/<\/Directory>/ s/AllowOverride None/AllowOverride All/' /etc/apache2/apache2.conf

# Allow uploading up to 10MB avatars and PDF resumes
RUN printf "upload_max_filesize = 10M\npost_max_size = 12M\n" > /usr/local/etc/php/conf.d/uploads.ini

EXPOSE 80

# Bind Apache dynamically to $PORT (for Render) while defaulting to 80
CMD ["sh", "-c", "sed -i \"s/Listen 80/Listen ${PORT:-80}/g\" /etc/apache2/ports.conf && sed -i \"s/:80/:${PORT:-80}/g\" /etc/apache2/sites-available/000-default.conf && exec apache2-foreground"]
