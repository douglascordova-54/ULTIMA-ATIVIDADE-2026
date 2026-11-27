from flask import Flask, request, jsonify
from flask_cors import CORS
from conexao import conectar

app = Flask