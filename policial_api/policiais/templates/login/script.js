document.getElementById('login-form').addEventListener('submit', function (event) {
    event.preventDefault();  // Evita o envio padrão do formulário
    var username = document.getElementById('username').value;
    var password = document.getElementById('password').value;

    fetch('/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded'
        },
        body: 'username=' + username + '&password=' + password
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            window.location.href = data.redirect_url;  // Redireciona conforme a resposta do servidor
        } else {
            document.getElementById('error-message').textContent = data.error_message;  // Exibe erro se houver
        }
    });
});
