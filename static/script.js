document.addEventListener('DOMContentLoaded', () => {
    // Menu Hambúrguer para Responsividade
    const hamburgerMenu = document.querySelector('.hamburger-menu');
    const navList = document.querySelector('.nav-list');

    if (hamburgerMenu && navList) {
        hamburgerMenu.addEventListener('click', () => {
            navList.classList.toggle('active');
            hamburgerMenu.classList.toggle('active');
        });

        // Fechar o menu ao clicar em um item (para navegação suave)
        document.querySelectorAll('.nav-list li a').forEach(item => {
            item.addEventListener('click', () => {
                navList.classList.remove('active');
                hamburgerMenu.classList.remove('active');
            });
        });
    }

    // Funcionalidade para copiar chave Pix
    const copyPixButtons = document.querySelectorAll('.copy-pix');
    copyPixButtons.forEach(button => {
        button.addEventListener('click', () => {
            const pixKey = button.dataset.pix;
            navigator.clipboard.writeText(pixKey).then(() => {
                const originalText = button.textContent;
                button.textContent = 'Copiado!';
                setTimeout(() => {
                    button.textContent = originalText;
                }, 2000);
            }).catch(err => {
                console.error('Falha ao copiar texto: ', err);
                alert('Erro ao copiar a chave Pix. Por favor, copie manualmente: ' + pixKey);
            });
        });
    });

    // Animação de rolagem suave para links de âncora
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();

            const targetId = this.getAttribute('href');
            const targetElement = document.querySelector(targetId);

            if (targetElement) {
                // Ajusta o scroll para levar em conta o cabeçalho fixo
                const headerOffset = document.querySelector('header').offsetHeight;
                const elementPosition = targetElement.getBoundingClientRect().top;
                const offsetPosition = elementPosition + window.pageYOffset - headerOffset;

                window.scrollTo({
                    top: offsetPosition,
                    behavior: "smooth"
                });
            }
        });
    });

    // Validação e envio de formulários com feedback
    const forms = {
        voluntario: document.getElementById('form-voluntario'),
        aluno: document.getElementById('form-aluno'),
        parceiro: document.getElementById('form-parceiro')
    };

    Object.entries(forms).forEach(([tipo, form]) => {
        if (form) {
            form.addEventListener('submit', (e) => {
                // Validação básica antes do envio
                const inputs = form.querySelectorAll('input[required], textarea[required], select[required]');
                let isValid = true;

                inputs.forEach(input => {
                    if (!input.value.trim()) {
                        isValid = false;
                        input.style.borderColor = '#dc3545';
                    } else {
                        input.style.borderColor = '';
                    }
                });

                if (!isValid) {
                    e.preventDefault();
                    alert('Por favor, preencha todos os campos obrigatórios.');
                    return;
                }

                // Validação de email
                const emailInput = form.querySelector('input[type="email"]');
                if (emailInput && !isValidEmail(emailInput.value)) {
                    e.preventDefault();
                    emailInput.style.borderColor = '#dc3545';
                    alert('Por favor, insira um e-mail válido.');
                    return;
                }

                // Se usar Formspree (comentado para não interferir)
                // O formulário será enviado normalmente para a URL do action

                // Para testes locais sem backend, descomente abaixo:
                // e.preventDefault();
                // alert(`Sua inscrição de ${tipo} foi enviada com sucesso! Entraremos em contato em breve.`);
                // form.reset();
            });
        }
    });

    // Função auxiliar para validar email
    function isValidEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }

    // Otimização de performance: lazy loading de imagens
    if ('loading' in HTMLImageElement.prototype) {
        // Browser suporta lazy loading nativo
        const images = document.querySelectorAll('img[loading="lazy"]');
        images.forEach(img => {
            img.src = img.src;
        });
    } else {
        // Fallback para browsers antigos
        const script = document.createElement('script');
        script.src = 'https://cdnjs.cloudflare.com/ajax/libs/lazysizes/5.3.2/lazysizes.min.js';
        document.body.appendChild(script);
    }
});