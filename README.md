# agenda-eventos-revisao

## Perguntas
1. Porque o Admin usa ModelForm por debaixo dos panos. Ambos inspecionam automaticamente a estrutura do Model vinculado, o que inclui a lista de validadores. No ModelForm não é preciso redeclerar manualmente um campo, pois isso iria sobrescrever as definições vindas do Model.

2. Um validator é uma função anexada diretamente a um campo específico, enquanto o clean_campo() é usado para validações de um formulário, permitindo modificar/retornar o valor limpo. A regra do passo 4 envolve a limpeza/formatação de um campo, exigindo assim o uso do clean_campo(), que serve justamente para isso.

3. O get retorna o valor de forma segura (nesse cenário, None), mesmo em caso de algum erro de validação, permitindo que o código continue sem quebrar.

4. Dessa maneira ela seria uma variável global, ficando "congelada no momento em que a aplicação foi criada.

5. Validações no front servem para feedback, mas a segurança  é garantida na validação do lado do servidor, com a garantia de que os dados recebidos são seguros e válidos.

6. Arquivos estáticos são os que fazem parte do desenvolvimento da aplicação, como CSS e JS. Já arquivos de mídia são aqueles que o usuário envia. No banco, o que fica guardado é uma string de texto contendo o caminho relativo de onde o arquivo foi armazenado.

7. Não acontece nenhum erro, porém o arquivo não é enviado. O nome do arquivo é enviado como texto simples, e o envio do formulário é feito porque o Django entende que o usuário apenas optou por não enviar um arquivo, já que ele é opcional.

8. Ela faz isso, porém por debaixo dos panos, diferente do modelo FBV que passa request.FILES diretamente em seu escopo.

9. Na ausência de templates, o Django utiliza o nome do modelo em letras minúsculas e o nome do object (genérico) para formação do template_name.

10. Pelo padrão, requisições GET são para leitura e visualização, não para alterar dados. No template de deleção, o GET exibe a mensagem de exclusão. Porém, para excluir, é usado o POST, a fim de evitar exclusões acidentais e usar a proteção contra ataques CSRF (só tem em POST).

11. Ele renderiza campos ocultos essenciais para o controle do formset no servidor. Se for retirado, vai dar erro, porque os dados estarão ausentes/adulterados.

12. No momento em que o formset é instanciado no POST, o objeto Event ainda não existe no banco de dados. Daí, ele precisa ser primeiro instanciado para depois ser salvo, ganhando um ID.

13. O transaction garante que caso ocorra qualquer falha, a operação seja desfeita. Um exemplo seria que, sem ele, um objeto de Evento poderia ser salvo com sucesso, mas logo após dar erro ao salvar o formset. Assim, a operação ficaria incompleta.

14. O mixin já salva o formulário principal manualmente, então não é preciso chamar o método, que faz esse salvamento e redireciona para a URL de sucesso. Se chamasse, haveria duplicação de dados.

15. O mixin vem primeiro porque sobrescreve métodos da CreateView. Se CreateView viesse primeiro, os métodos padrão dela seriam sobrepostos.

16. Não, um formset serve para gerenciar vários formulários iguais. Em uma relação 1:1, precisaria só d eum formulário principal e um formulário secundário.

17. Autenticação é o processo de identificar o usuário e autorização é identificar quais ações um usuário pode realizar. No projeto, autenticação acontece quando o usuário realiza login com suas credenciais, enquanto autorização, aparece nas restrições de edição e exclusão de eventos.

18. Cookie é um pequeno dado armazenado pelo navegador, que pode ser enviado ao servidor nas requisições HTTP. Sessão é um mecanismo utilizado pelo Django para guardar informações relacionadas ao usuário. São tipos de cookies: csrftoken (utilizado na proteção contra ataques CSRF), sessionid (identifica a sessão do usuário no servidor).

19. O logout é realizado por um form POST porque essa operação altera o estado da sessão, encerrando a autenticação. Também permite utilizar a proteção CSRF. Se utilizar um link para acessar a rota de logout por GET, o Django retorna 405 Method Not Allowed, pois a LogoutView atual espera uma requisição POST.

20. Isso acontece porque um ModelForm comum não garante que a senha seja armazenada utilizando o mecanismo de hash do Django. Se a senha for salva diretamente no campo password, vai ficar como texto puro, causando falta de segurança. o UserCreationForm resolve isso porque já possui mecanismos próprios para criação de usuários envolvendo armazenamento de senha com hash.

21. Isso acontece porque um usuário pode digitar diretamente a URL de edição no navegador, mesmo que o botão esteja oculto. Por isso, também é necessário implementar verificações de autorização na View, utilizando, por exemplo, AuthorRequiredMixin

23. Porque o autor do evento deve ser definido automaticamente pelo sistema, utilizando o usuário autenticado, e não escolhido livremente por quem está preenchendo o formulário.