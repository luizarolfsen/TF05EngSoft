# TF05EngSoft
Código e instruções do TF da Aula 05 de Engenharia de Software

Imagine a **POO** como a forma de projetar e construir uma moto.

- **Classe (Moto)**: A classe é o manual de instruções, o projeto ou o "molde" da moto. Ela define que toda moto terá um **chassi**, um **motor**, uma **cor** e um número de **rodas** (atributos). Além disso, ela define que toda moto pode **ligar()**, **acelerar()** e **frear()** (métodos). O manual não é a moto em si, mas o que permite construí-la.
- **Objeto (minha_moto)**: O objeto é a moto pronta, aquela que você comprou e está na sua garagem. É uma **instância** concreta da classe Moto. Ela tem valores específicos para seus atributos, como cor = 'vermelha', chassi = 'XYZ123' e motor = '250cc'.
- **Atributo (cor, motor)**: São as características da moto, como a cor, o motor e o tipo de pneu.
- **Método (acelerar(), frear())**: São as ações que a moto pode realizar, como acelerar ou frear.
- **Encapsulamento**: O motor da moto é um ótimo exemplo. Você não precisa saber como o motor funciona internamente (as peças se movendo, a combustão, etc.) para acelerar. A alavanca do acelerador é a única interface que você precisa para interagir com a complexidade interna. Isso protege o motor de manipulações indevidas e simplifica o uso para o piloto.
- **Herança**: A partir da classe Moto, podemos criar classes mais específicas, como MotoEsportiva ou MotoDeTrilha. A MotoEsportiva **"É-UMA"** Moto. Ela herda todos os atributos e métodos da classe Moto, mas pode ter características e métodos adicionais, como um atributo aerofolio e um método ativar_turbo(). Isso evita duplicar código e cria uma hierarquia lógica.
- **Polimorfismo**: Imagine que o método frear() existe tanto na classe Moto quanto nas classes MotoEsportiva e MotoDeTrilha. Em uma moto comum, frear() pode apenas acionar os freios a disco, enquanto que em uma MotoEsportiva, o método frear() pode também acionar o freio motor, agindo de forma diferente. Apesar de o nome do método ser o mesmo, cada tipo de moto o executa de uma maneira específica, dependendo do seu tipo.

**Exercício de Programação em Python**

**Objetivo:** Implementar as classes de moto usando os conceitos de Herança e Polimorfismo.

**Crie a classe base Veiculo:**

Ela deve ter os atributos marca, modelo e ano.

Crie um método ligar_motor() que exibe uma mensagem genérica como "O motor do veículo está ligado.".

**Crie a classe Carro que herda de Veiculo:**

Não adicione novos atributos ou métodos, apenas chame o construtor da classe pai.

Sobrescreva o método ligar_motor() para exibir "O motor do carro está ligado.".

**Crie a classe Moto que herda de Veiculo:**

Adicione o atributo cilindradas no construtor.

Sobrescreva o método ligar_motor() para exibir "O motor da moto está ligado com [cilindradas] cilindradas.".

**Teste as classes:**

Crie uma lista de veículos que inclua instâncias de Veiculo, Carro e Moto.

Percorra essa lista em um loop for e chame o método ligar_motor() para cada veículo. Observe como o polimorfismo faz com que a mensagem correta seja exibida para cada tipo de veículo.

**Dica:** Lembre-se de usar super().__init__() para chamar o construtor da classe pai na sua classe filha.

Este exercício vai te ajudar a praticar a implementação de herança e polimorfismo em um contexto simples e divertido!