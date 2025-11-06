from flask import Flask, render_template, send_file, request, jsonify
import qrcode
from io import BytesIO

app = Flask(__name__)

# Sample data for your shoes
shoes = [
  {"name": "Jordan 4 UNC", "image": "j4unc.webp", "size": "44.5", "condition": "Ds, Og all", "price": "120 000 Ft - 310 €"},
  {"name": "Nike SB Dunk Low Strange Love", "image": "strangelove.avif", "size": "43", "condition": "Good condition, Box", "price": "140 000 Ft - 365 €"},
  {"name": "Nike SB Dunk Low Chunky Dunky", "image": "chunkydunky.webp", "size": "42", "condition": "Really good condition fullstar, Box", "price": "220 000 Ft - 570 €"},
  {"name": "Jordan 1 Low Travis Mocha", "image": "mocha.avif", "size": "44", "condition": "Really good cond, Damaged box+laces", "price": "180 000 Ft - 465 €"},
  {"name": "Nike Airmax 97 Sean Wotherspoon", "image": "airmax97.webp", "size": "44", "condition": "Really good cond, Og none", "price": "150 000 Ft - 390 €"},
  {"name": "Jordan 1 Low Travis Reverse Mocha", "image": "reverse.webp", "size": "42", "condition": "Really good cond fullstar, Damaged box+laces", "price": "220 000 Ft - 570 €"},
  {"name": "Air Force 1 Off-White Volt", "image": "owaf.webp", "size": "42", "condition": "DS, Og all", "price": "160 000 Ft - 415 €"},
  {"name": "Jordan 1 Low Travis Medium Olive", "image": "medolive.webp", "size": "42.5", "condition": "Ds, Og all", "price": "180 000 Ft - 465 €"},
  {"name": "Jordan 4 Oreo", "image": "oreo.webp", "size": "42.5", "condition": "Really good cond fullstar, Og all", "price": "80 000 Ft - 210 €"},
  {"name": "Travis Air Force 1 Fossil", "image": "fossil.webp", "size": "45", "condition": "Really good cond fullstar, Og all", "price": "110 000 Ft - 285 €"},
  {"name": "Jordan 4 Military Black", "image": "military.webp", "size": "42.5", "condition": "Vnds, Og all", "price": "100 000 Ft - 260 €"},
  {"name": "Louis Vuitton Trainer Blue Denim", "image": "lv.jpg", "size": "Lv10", "condition": "Ds, Og all", "price": "350 000 Ft - 905 €"},
  {"name": "Jordan 4 Metallic Purple", "image": "purple.webp", "size": "43", "condition": "Vnds, Og all", "price": "100 000 Ft - 260 €"},
  {"name": "Nike SB Dunk Low What The Paul", "image": "paul.jpg", "size": "42", "condition": "Vnds, Og all", "price": "120 000 Ft - 310 €"},
  {"name": "Nike SB Dunk Low Grateful Dead", "image": "grateful.jpg", "size": "43", "condition": "Vnds, Og all, damaged box", "price": "150 000 Ft - 390 €"},
  {"name": "Jordan 4 What The", "image": "whatthe.avif", "size": "43", "condition": "Really good, Og all", "price": "70 000 Ft - 185 €"},
  {"name": "Jordan 4 Pine Green", "image": "pinegreen.webp", "size": "42", "condition": "Vnds, Og all", "price": "90 000 Ft - 235 €"},
  {"name": "Nike SB Dunk Low Panda Pigeon SIGNED", "image": "pigeon.avif", "size": "43", "condition": "Vnds, Og all", "price": "145 000 Ft - 375 €"},
  {"name": "Jordan 1 Low Travis Phantom", "image": "phantom.webp", "size": "42", "condition": "Really good cond, Og all", "price": "180 000 Ft - 465 €"},
  {"name": "Jordan 4 Union Guava", "image": "guava.avif", "size": "42", "condition": "Really good cond, Og all", "price": "95 000 Ft - 245 €"},
  {"name": "Jordan 4 Union Desert Moss", "image": "moss.avif", "size": "42", "condition": "Good cond small flaw, Og all", "price": "60 000 Ft - 155 €"},
  {"name": "Jordan 1 Off-White UNC", "image": "j1ow.jpg", "size": "44", "condition": "Good cond fullstar, Repbox + Laces + Zip", "price": "180 000 Ft - 465 €"},
  {"name": "Amiri Ma-1", "image": "amiri.webp", "size": "41", "condition": "Ds, Og all", "price": "170 000 Ft - 440 €"},
  {"name": "Nike SB Dunk Low Travis Scott", "image": "travissb.avif", "size": "42", "condition": "Good cond few flaws, Og all", "price": "170 000 Ft - 440 €"},
  {"name": "Yeezy 350 compact", "image": "yeezy.webp", "size": "42 2/3", "condition": "Ds, Og all", "price": "30 000 Ft - 80 €"},
  {"name": "Nike Airmax 97 Sean Wotherspoon", "image": "airmax97.webp", "size": "42", "condition": "Good cond, Og none", "price": "115 000 Ft - 300 €"},
  {"name": "Jordan 1 Low Travis Medium Olive", "image": "medolive.webp", "size": "42.5", "condition": "Ds, Og all", "price": "180 000 Ft - 465 €"},
  {"name": "Jordan 4 Metallic Green", "image": "j4green.webp", "size": "42.5", "condition": "Ds, Og all", "price": "100 000 Ft - 260 €"},
  {"name": "Jordan 4 Metallic Orange", "image": "j4orange.jpg", "size": "43", "condition": "Vnds, Og all", "price": "90 000 Ft - 235 €"},
  {"name": "Nike SB Dunk Low Orange Lobster", "image": "lobster.avif", "size": "42", "condition": "Vnds, Og all", "price": "100 000 Ft - 260 €"},
  {"name": "Lanvin x Gallery Dept", "image": "lanvinxgdjo.jpg", "size": "42", "condition": "Really good cond, Og none", "price": "120 000 Ft - 310 €"},
  {"name": "Balenciaga LED Track Grey", "image": "balenciaga_led.avif", "size": "41", "condition": "Good condition, Og all", "price": "150 000 Ft - 390 €"},
  {"name": "Dior B30 Black & White", "image": "b30.webp", "size": "41", "condition": "Really good condition, Box", "price": "185 000 Ft - 480 €"},
  {"name": "Nike Blazer Off-White Serena", "image": "blazer.jpg", "size": "43", "condition": "Good condition, rep box + zip", "price": "70 000 Ft - 185 €"},
  {"name": "Nike Dunk Low Off-Wite Lot 29 ", "image": "lot29.jpg", "size": "42.5", "condition": "Vnds, Og all", "price": "80 000 Ft - 210 €"},
  {"name": "Dior B23", "image": "b23high.webp", "size": "43", "condition": "Vnds, Og all", "price": "130 000 Ft - 335 €"},
  {"name": "Jordan 4 Black Cat", "image": "blackcat.avif", "size": "42.5", "condition": "Really good cond, Og all", "price": "120 000 Ft - 310 €"},
  {"name": "Jordan 4 Pure Money", "image": "puremoney.avif", "size": "42.5", "condition": "Really good cond, Og all", "price": "85 000 Ft - 220 €"}
]

@app.route("/")
def index():
    return render_template("index.html", shoes=shoes)

@app.route("/filter")
def filter_shoes():
    """API endpoint for filtering shoes"""
    conditions = request.args.getlist('condition')
    
    filtered_shoes = shoes
    
    if conditions:
        filtered_shoes = []
        for shoe in shoes:
            shoe_condition_lower = shoe["condition"].lower()
            for condition in conditions:
                if condition == "DS":
                    # Match DS (case-insensitive)
                    if shoe_condition_lower.startswith("ds"):
                        filtered_shoes.append(shoe)
                        break
                elif condition == "VNDS":
                    # Match VNDS or PADS (case-insensitive)
                    if shoe_condition_lower.startswith("vnds") or shoe_condition_lower.startswith("pads"):
                        filtered_shoes.append(shoe)
                        break
                elif condition == "Used":
                    # Match everything else that isn't DS, VNDS, or PADS
                    if not shoe_condition_lower.startswith("ds") and \
                       not shoe_condition_lower.startswith("vnds") and \
                       not shoe_condition_lower.startswith("pads"):
                        filtered_shoes.append(shoe)
                        break
    
    return jsonify(filtered_shoes)

@app.route("/qr")
def qr_stocklist():
    url = "https://tmbalint.pythonanywhere.com/"  # live stocklist URL
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    buf = BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)

    return send_file(buf, mimetype='image/png')

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)