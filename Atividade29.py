# Simule um sistema que solicita uma senha e,
#  em seguida, um código de verificação. 
# O login só deve ser autorizado se ambos estiverem corretos.
#  Caso contrário, exiba uma mensagem de erro.

print('Para fazer o login digite a sua senha em seguida seu codigo de verificação')
usuario_senha= input('Digite a sua senha: ')
usuario_codigo= input('Digete o seu código de verificação: ')

senha = "Savio123"
codigo_verificação= "12345"
if usuario_senha == senha and usuario_codigo == codigo_verificação:
    print('Login realizado com êxito')
else:
    print('Erro!')
