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

    const contatoForm = document.getElementById('form-contato');
    if (contatoForm) {
        const feedback = document.getElementById('contato-feedback');
        const endpoint = contatoForm.dataset.endpoint;

        contatoForm.addEventListener('submit', async (event) => {
            event.preventDefault();
            feedback.textContent = 'Enviando sua inscrição...';

            const payload = {
                nome: contatoForm.nome.value.trim(),
                email: contatoForm.email.value.trim(),
                telefone: contatoForm.telefone.value.trim(),
                participacao: contatoForm.participacao.value,
                mensagem: contatoForm.mensagem.value.trim(),
            };

            if (!payload.nome || !payload.email || !payload.telefone || !payload.participacao || !payload.mensagem) {
                feedback.textContent = 'Por favor, preencha todos os campos obrigatórios.';
                return;
            }

            if (!isValidEmail(payload.email)) {
                feedback.textContent = 'Informe um e-mail válido.';
                return;
            }

            try {
                const response = await fetch(endpoint, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': getCsrfToken(),
                    },
                    body: JSON.stringify(payload),
                });

                const data = await response.json();
                if (!response.ok) {
                    throw new Error(data.error || 'Erro ao enviar inscrição');
                }

                contatoForm.reset();
                feedback.textContent = data.message || 'Inscrição enviada com sucesso!';
            } catch (error) {
                console.error(error);
                feedback.textContent = 'Não foi possível enviar. Tente novamente mais tarde.';
            }
        });
    }

    function isValidEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }

    function getCsrfToken() {
        const name = 'csrftoken';
        const cookies = document.cookie ? document.cookie.split('; ') : [];
        for (const cookie of cookies) {
            const [key, value] = cookie.split('=');
            if (key === name) {
                return decodeURIComponent(value);
            }
        }
        return '';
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
