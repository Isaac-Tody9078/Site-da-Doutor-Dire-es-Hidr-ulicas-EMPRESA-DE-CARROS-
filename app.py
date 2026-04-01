from flask import Flask, render_template, jsonify

app = Flask(__name__)

servicos = [
    {
        "id": 1,
        "titulo": "Diagnóstico Completo",
        "icone": "🔍",
        "descricao": "Avaliação detalhada de toda a direção hidráulica",
        "etapas": [
            "Inspeção visual da bomba hidráulica, mangueiras e reservatório",
            "Verificação do nível e condição do fluido de direção",
            "Teste de pressão do sistema com manômetro especializado",
            "Análise do ruído e vibração ao girar o volante",
            "Checagem das borrachas e vedações por desgaste ou vazamento",
            "Relatório completo com laudo técnico detalhado"
        ],
        "tempo": "1–2 horas",
        "garantia": "Diagnóstico gratuito na 1ª visita"
    },
    {
        "id": 2,
        "titulo": "Troca do Fluido Hidráulico",
        "icone": "💧",
        "descricao": "Substituição do óleo da direção para restaurar desempenho",
        "etapas": [
            "Drenagem completa do fluido antigo e contaminado do reservatório",
            "Limpeza interna do reservatório com solvente especial",
            "Inspeção do filtro interno da bomba — substituição se necessário",
            "Abastecimento com fluido homologado pelo fabricante do veículo",
            "Purga do ar do sistema girando o volante de batente a batente",
            "Verificação do nível final e teste de funcionamento em bancada"
        ],
        "tempo": "30–60 minutos",
        "garantia": "6 meses de garantia"
    },
    {
        "id": 3,
        "titulo": "Reforma da Bomba Hidráulica",
        "icone": "⚙️",
        "descricao": "Recondicionamento completo da bomba de pressão",
        "etapas": [
            "Remoção da bomba do veículo com cuidado nas conexões",
            "Desmontagem total: rotor, palhetas, tampas e vedações",
            "Limpeza ultrassônica de todas as peças metálicas",
            "Substituição do kit completo de vedação (retentores e anéis-O)",
            "Verificação dimensional do rotor e carcaça com paquímetro",
            "Remontagem, regulagem da pressão e teste em bancada hidráulica"
        ],
        "tempo": "1–3 dias úteis",
        "garantia": "12 meses de garantia"
    },
    {
        "id": 4,
        "titulo": "Reforma da Caixa de Direção",
        "icone": "🔧",
        "descricao": "Revisão completa da caixa de direção hidráulica",
        "etapas": [
            "Remoção da caixa de direção do veículo e limpeza externa",
            "Desmontagem: pistão, válvula rotativa, pinhão e cremalheira",
            "Avaliação de desgaste das engrenagens e superfícies de contato",
            "Substituição de todos os retentores, vedações e buchas internas",
            "Ajuste do pré-torque do pinhão conforme especificação técnica",
            "Teste de pressão pós-montagem e verificação de folga zero"
        ],
        "tempo": "2–4 dias úteis",
        "garantia": "12 meses de garantia"
    },
    {
        "id": 5,
        "titulo": "Troca de Mangueiras",
        "icone": "🔩",
        "descricao": "Substituição das mangueiras de alta e baixa pressão",
        "etapas": [
            "Identificação das mangueiras com vazamento ou deterioração",
            "Alívio da pressão do sistema antes da remoção das mangueiras",
            "Remoção das conexões com ferramental específico sem danificar roscas",
            "Instalação de mangueiras novas com encaixes e abraçadeiras originais",
            "Reabastecimento do fluido e purga completa do sistema",
            "Teste de estanqueidade sob pressão máxima de operação"
        ],
        "tempo": "1–2 horas",
        "garantia": "6 meses de garantia"
    },
    {
        "id": 6,
        "titulo": "Alinhamento e Balanceamento",
        "icone": "🎯",
        "descricao": "Ajuste geométrico para direção precisa e segura",
        "etapas": [
            "Inspeção das bandejas, terminais de direção e barra estabilizadora",
            "Posicionamento do veículo na plataforma de alinhamento a laser",
            "Leitura dos ângulos: cáster, câmber e convergência em tempo real",
            "Ajuste dos ângulos conforme tabela do fabricante do veículo",
            "Balanceamento dinâmico das rodas com máquina computadorizada",
            "Test-drive final para validação da centralidade e resposta da direção"
        ],
        "tempo": "1–2 horas",
        "garantia": "3 meses de garantia"
    }
]

depoimentos = [
    {"nome": "Carlos Silva", "texto": "Meu carro voltou a dirigir como novo! Serviço impecável e honesto.", "nota": 5},
    {"nome": "Ana Souza", "texto": "Tentei em 3 lugares antes e só aqui resolveram o problema de verdade.", "nota": 5},
    {"nome": "Roberto Faria", "texto": "Preço justo, rapidez e qualidade. Indico para todo mundo em Lavras!", "nota": 5},
    {"nome": "Márcia Lima", "texto": "Atendimento excelente, explicaram tudo com clareza antes de começar.", "nota": 5},
]

@app.route("/")
def index():
    return render_template("index.html", servicos=servicos, depoimentos=depoimentos)

@app.route("/servico/<int:servico_id>")
def servico_detalhe(servico_id):
    servico = next((s for s in servicos if s["id"] == servico_id), None)
    if servico:
        return render_template("servico.html", servico=servico)
    return "Serviço não encontrado", 404

@app.route("/api/servicos")
def api_servicos():
    return jsonify(servicos)

if __name__ == "__main__":
    app.run(host="192.168.20.105", port=5000, debug=True)
