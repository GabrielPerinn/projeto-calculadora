# Projeto Calculadora

Este repositório contém duas versões de uma calculadora simples:

- **calculadora.sh** → script em Shell (macOS/Linux).
- **calculadora.py** → script em Python 3 (macOS/Linux/Windows).
- **comandos.txt** → comandos usados para tornar o `.sh` executável e rodar.

## Como executar o arquivo `.sh` (macOS/Linux)

```bash
chmod 744 calculadora.sh
./calculadora.sh
```

> Se aparecer `permission denied`, confira se está no mesmo diretório e se a permissão está correta.

## Como executar o arquivo `calculadora.py`

```bash
python3 calculadora.py
```

## Estrutura sugerida do repositório

```
projeto-calculadora/
├── calculadora.sh
├── calculadora.py
├── comandos.txt
└── README.md
```

## Observações

- O script `.sh` usa **/bin/bash**. Em macOS recentes funciona normalmente.
- O Python recomendado é **3.8+**. Confira com `python3 --version`.
