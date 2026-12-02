# Exercícios em Python

Exercícios avulsos de terminal feitos durante os estudos de Ciência da Computação. Esta coleção complementa a [coleção anterior](https://github.com/M-Avanzo/CC-Project).

| Arquivo | Exercício |
| --- | --- |
| `cadastro_usuario.py` | Coleta e confirmação de dados com saída formatada pela biblioteca Rich. |
| `mes_atual.py` | Exibe no terminal o calendário do mês atual. |
| `fibonacci.py` | Lista os termos de Fibonacci abaixo de 70. |
| `numero_primo.py` | Classifica um número inteiro como primo ou não primo. |
| `conversor_audio.py` | Converte um áudio para MP3 chamando o FFmpeg pelo Python. |

## Executar

Na raiz da pasta, execute por exemplo `python fibonacci.py` ou `python numero_primo.py`.

Para o cadastro, instale a dependência com `python -m pip install -r requirements.txt`. Use informações fictícias durante a demonstração. O script usa a senha apenas para conferência da digitação e não armazena o cadastro.

Para o conversor, instale o FFmpeg e confirme que o comando `ffmpeg` está no PATH. Ajuste `entrada` e `saida` no script para seus arquivos de teste.
