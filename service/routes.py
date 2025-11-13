from flask import Flask, jsonify, request, abort


def find_by_availability(available: bool) -> List[Dict[str, Any]]:
return [p for p in _PRODUCTS if p["available"] == available]




# --- Flask routes ---
@app.route("/products", methods=["GET"])
def products_index():
name = request.args.get("name")
category = request.args.get("category")
available = request.args.get("available")


if name:
result = find_by_name(name)
elif category:
result = find_by_category(category)
elif available is not None:
# available expected as 'true' or 'false'
av = available.lower() in ("1", "true", "yes")
result = find_by_availability(av)
else:
result = list_all()
return jsonify(result), 200




@app.route("/products/<int:pid>", methods=["GET"])
def product_get(pid):
p = get_product(pid)
if not p:
return jsonify({"error": "not found"}), 404
return jsonify(p), 200




@app.route("/products", methods=["POST"])
def product_create():
data = request.get_json() or {}
p = create_product(data)
return jsonify(p), 201




@app.route("/products/<int:pid>", methods=["PUT"])
def product_update(pid):
data = request.get_json() or {}
p = update_product(pid, data)
if not p:
return jsonify({"error": "not found"}), 404
return jsonify(p), 200




@app.route("/products/<int:pid>", methods=["DELETE"])
def product_delete(pid):
ok = delete_product(pid)
if not ok:
return jsonify({"error": "not found"}), 404
return jsonify({"deleted": pid}), 200




# Utility used by tests to reset store
def _reset_store():
global _PRODUCTS, _NEXT_ID
_PRODUCTS = []
_NEXT_ID = 1




if __name__ == "__main__":
app.run(debug=True)