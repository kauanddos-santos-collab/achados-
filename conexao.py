import mysql.connector  #agora irei conectar o meu workbench sql com o vs code

def conectar(): 
    return mysql.connector.connect( 
        host="localhost",   # endereço do servidor MySQL
        user="root",        # Usuário do banco de dados
        password="root@root",        # Senha do MySQL (altere se houver)
        database="achados_perdidos" #nome do banco criado no módulo 2


    
    ) 
 

 
