from flask import Blueprint, render_template, request, redirect
import string, random

main = Blueprint('main', __name__)

url_mapping = {}

@main.route('/', methods=['GET', 'POST'])
def index():
    short_url = None
    if request.method == 'POST':
        long_url = request.form.get('long_url')
        if long_url:
            short_code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
            url_mapping[short_code] = long_url
            short_url = request.host_url + short_code
    return render_template('index.html', short_url=short_url)

@main.route('/<short_code>')
def redirect_to_url(short_code):
    long_url = url_mapping.get(short_code)
    if long_url:
        return redirect(long_url)
    return "URL not found", 404
