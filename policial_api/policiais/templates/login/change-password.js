document.getElementById('change-password-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    const oldPassword = document.getElementById('old-password').value;
    const newPassword = document.getElementById('new-password').value;
    const confirmPassword = document.getElementById('confirm-password').value;
    const errorMessage = document.getElementById('error-message');
    const successMessage = document.getElementById('success-message');

    // Validação básica no frontend
    if (newPassword !== confirmPassword) {
        errorMessage.textContent = 'As senhas não coincidem.';
        return;
    }

    try {
        const response = await fetch('http://localhost:8000/api/v1/change-password/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${localStorage.getItem('access_token')}`
            },
            body: JSON.stringify({
                old_password: oldPassword,
                new_password: newPassword
            }),
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.old_password ? data.old_password[0] : 
                          data.new_password ? data.new_password[0] : 
                          'Erro ao alterar senha');
        }

        successMessage.textContent = 'Senha alterada com sucesso! Redirecionando...';
        successMessage.style.color = 'green';
        errorMessage.textContent = '';

        // Redireciona após 2 segundos
        setTimeout(() => {
            window.location.href = '/dashboard.html';
        }, 2000);
    } catch (error) {
        errorMessage.textContent = error.message;
        successMessage.textContent = '';
    }
});