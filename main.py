from flask import Flask, render_template_string, request
from app.services.booking_service import BookingService

app = Flask(__name__)
booking_service = BookingService()

booking_service.book_slot("Carlos Silva", "41999998888", "Corte + Barba", "2026-11-10 14:00")
booking_service.book_slot("Roberto Santos", "41988887777", "Corte Tradicional", "2026-11-10 15:00")

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Barbearia Navalha - Acessibilidade WCAG 2.1</title>
    <style>
        :root {
            --bg-body: #f8f9fa;
            --text-body: #212529;
            --card-bg: #ffffff;
            --border-color: #dee2e6;
            --header-bg: #1a1a1a;
            --header-text: #ffffff;
            --primary-btn: #c59b27;
            --primary-btn-text: #000000;
            --base-font-size: 16px;
        }

        /* Tema de Alto Contraste (WCAG 2.1 AAA - Ratio >= 7:1) */
        body.high-contrast {
            --bg-body: #000000;
            --text-body: #ffffff;
            --card-bg: #121212;
            --border-color: #ffff00;
            --header-bg: #000000;
            --header-text: #ffff00;
            --primary-btn: #ffff00;
            --primary-btn-text: #000000;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background-color: var(--bg-body);
            color: var(--text-body);
            font-size: var(--base-font-size);
            margin: 0;
            padding: 20px;
            transition: background 0.3s, color 0.3s;
        }
        .container {
            max-width: 820px;
            margin: 0 auto;
        }
        /* Barra de Acessibilidade Superior */
        .accessibility-bar {
            background: #2b2b2b;
            color: #fff;
            padding: 10px 16px;
            border-radius: 6px;
            margin-bottom: 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        body.high-contrast .accessibility-bar {
            background: #000;
            border: 2px solid #ffff00;
        }
        .acc-btn {
            background: #444;
            color: #fff;
            border: 1px solid #777;
            padding: 8px 14px;
            border-radius: 4px;
            cursor: pointer;
            font-size: 14px;
            font-weight: bold;
            min-height: 44px; /* Target size WCAG */
        }
        body.high-contrast .acc-btn {
            background: #ffff00;
            color: #000;
            border: 2px solid #ffffff;
        }
        header {
            background-color: var(--header-bg);
            color: var(--header-text);
            padding: 24px;
            border-radius: 8px;
            text-align: center;
            margin-bottom: 24px;
            border: 2px solid var(--border-color);
        }
        .card {
            background: var(--card-bg);
            border: 2px solid var(--border-color);
            border-radius: 8px;
            padding: 24px;
            margin-bottom: 24px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
        }
        input, select {
            width: 100%;
            padding: 12px;
            border: 2px solid var(--border-color);
            border-radius: 6px;
            font-size: 1rem;
            box-sizing: border-box;
            background: var(--card-bg);
            color: var(--text-body);
            min-height: 48px;
        }
        .btn-submit {
            background-color: var(--primary-btn);
            color: var(--primary-btn-text);
            border: 2px solid #000;
            padding: 14px;
            font-size: 1.1rem;
            font-weight: bold;
            border-radius: 6px;
            cursor: pointer;
            width: 100%;
            min-height: 48px;
            margin-top: 14px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 14px;
        }
        th, td {
            text-align: left;
            padding: 14px;
            border-bottom: 2px solid var(--border-color);
        }
        th { background: #333; color: #fff; }
        body.high-contrast th { background: #ffff00; color: #000; }
        .badge {
            display: inline-block;
            padding: 4px 10px;
            font-weight: bold;
            border-radius: 4px;
            background: #198754;
            color: #fff;
        }
        body.high-contrast .badge {
            background: #ffff00;
            color: #000;
            border: 1px solid #000;
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Barra de Recursos de Acessibilidade -->
        <div class="accessibility-bar" role="region" aria-label="Recursos de Acessibilidade">
            <span><strong>Acessibilidade (WCAG 2.1):</strong></span>
            <div>
                <button class="acc-btn" onclick="toggleContrast()" aria-label="Alternar modo de alto contraste">🌓 Alternar Alto Contraste</button>
                <button class="acc-btn" onclick="adjustFont(1)" aria-label="Aumentar tamanho do texto">A +</button>
                <button class="acc-btn" onclick="adjustFont(-1)" aria-label="Diminuir tamanho do texto">A -</button>
            </div>
        </div>

        <header>
            <h1>Barbearia Navalha</h1>
            <p>Sistema Operacional Inclusivo de Gestão e Agendamento</p>
        </header>

        <div class="card">
            <h2>Agendamento Acessível</h2>
            <form method="POST" action="/book">
                <div>
                    <label for="client_name">Nome Completo do Cliente:</label>
                    <input type="text" id="client_name" name="client_name" value="Lucas Ferreira" required>
                </div>
                <div style="margin-top: 12px;">
                    <label for="service_name">Serviço Desejado:</label>
                    <select id="service_name" name="service_name">
                        <option value="Corte + Barba Completa">Corte + Barba Completa - R$ 75,00</option>
                    </select>
                </div>
                <button type="button" class="btn-submit">Confirmar Agendamento</button>
            </form>
        </div>

        <div class="card">
            <h2>Horários Agendados (Listagem com Alto Contraste)</h2>
            <table aria-describedby="tabela-agendamentos">
                <thead>
                    <tr>
                        <th scope="col">Cliente</th>
                        <th scope="col">Telefone</th>
                        <th scope="col">Serviço</th>
                        <th scope="col">Horário</th>
                        <th scope="col">Status</th>
                    </tr>
                </thead>
                <tbody>
                    {% for app in appointments %}
                    <tr>
                        <td><strong>{{ app.client_name }}</strong></td>
                        <td>{{ app.client_phone }}</td>
                        <td>{{ app.service_name }}</td>
                        <td>{{ app.scheduled_at }}</td>
                        <td><span class="badge">{{ app.status }}</span></td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>

    <script>
        function toggleContrast() {
            document.body.classList.toggle('high-contrast');
        }
        let currentSize = 16;
        function adjustFont(step) {
            currentSize += (step * 2);
            if (currentSize < 14) currentSize = 14;
            if (currentSize > 24) currentSize = 24;
            document.documentElement.style.setProperty('--base-font-size', currentSize + 'px');
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE, appointments=booking_service.appointments)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
