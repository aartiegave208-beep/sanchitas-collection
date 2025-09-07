from flask import Flask, render_template, request, flash, redirect, url_for, jsonify
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a random secret key

@app.route('/')
def home():
    # Get some featured products for the home page
    products_dir = 'static/images/products'
    featured_products = []
    
    if os.path.exists(products_dir):
        all_files = os.listdir(products_dir)
        image_files = [f for f in all_files if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp'))]
        # Take first 6 images for featured section
        featured_products = image_files[:6]
    
    return render_template('index.html', featured_products=featured_products)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/collection')
def collection():
    # Get all product images
    products_dir = 'static/images/products'
    products = []
    
    if os.path.exists(products_dir):
        all_files = os.listdir(products_dir)
        products = [f for f in all_files if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp'))]
    
    return render_template('collection.html', products=products)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # Here you could save to database or send email
        # For now, we'll just flash a success message
        flash(f'Thank you {name}! Your message has been received. We will contact you soon.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)


    