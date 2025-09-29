from flask import Flask, render_template, request, send_from_directory

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        selected_image = request.form.get('image-selector')
        text_top = request.form.get('textTop') or ''
        text_bottom = request.form.get('textBottom') or ''
        selected_color = request.form.get('color-selector') or 'white'

        text_top_x = int(request.form.get('textTop_x') or 0)
        text_top_y = int(request.form.get('textTop_y') or 0)
        text_bottom_x = int(request.form.get('textBottom_x') or 0)
        text_bottom_y = int(request.form.get('textBottom_y') or 0)
        text_top_size = int(request.form.get('textTop_size') or 24)
        text_bottom_size = int(request.form.get('textBottom_size') or 24)


        return render_template('index.html',
                               selected_image=selected_image,
                               text_top=text_top,
                               text_bottom=text_bottom,
                               selected_color=selected_color,
                               text_top_x=text_top_x,
                               text_top_y=text_top_y,
                               text_bottom_x=text_bottom_x,
                               text_bottom_y=text_bottom_y,
                               text_top_size=text_top_size,
                               text_bottom_size=text_bottom_size
                               )
    else:
        return render_template('index.html',
                               selected_image='logo.svg',
                               text_top='',
                               text_bottom='',
                               selected_color='white',
                               text_top_x=0,
                               text_top_y=0,
                               text_bottom_x=0,
                               text_bottom_y=0,
                               text_top_size=24,
                               text_bottom_size=24)

@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)

if __name__ == '__main__':
    app.run(debug=True)
