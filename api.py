from flask import Flask, jsonify, request
from blockchain import Blockchain

app = Flask(__name__)
blockchain = Blockchain()


@app.route('/mine', methods=['POST'])
def mine():
    data = request.json.get("data")
    block = blockchain.mine_block(data)

    return jsonify({
        "message": "Block mined",
        "index": block.index,
        "hash": block.hash
    })


@app.route('/chain', methods=['GET'])
def chain():
    chain_data = []

    for block in blockchain.chain:
        chain_data.append(block.__dict__)

    return jsonify({
        "length": len(chain_data),
        "chain": chain_data
    })


@app.route('/validate', methods=['GET'])
def validate():
    chain = blockchain.chain

    for i in range(1, len(chain)):
        if chain[i].previous_hash != chain[i-1].hash:
            return jsonify({"valid": False})

    return jsonify({"valid": True})


if __name__ == '__main__':
    app.run(port=5000)