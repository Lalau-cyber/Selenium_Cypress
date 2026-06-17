const express = require('express');
const app = express();


app.use(express.json());
app.use(express.urlencoded({ extended: true }));


let tarefas = [];


// Criar nova tarefa
app.post('/tarefas', (req, res) => {
  const { nome } = req.body;


  if (!nome) {
    return res.status(400).json({ erro: 'Nome é obrigatório' });
  }


  const novaTarefa = {
    nome,
    feito: 'não feito',
  };


  tarefas.push(novaTarefa);


  res.status(201).json(novaTarefa);
});


// Listar tarefas
app.get('/tarefas', (req, res) => {
  res.json(tarefas);
});


// Editar tarefa
app.put('/tarefas', (req, res) => {
  const { nome, feito } = req.body;


  if (!nome || !feito) {
    return res.status(400).json({
      erro: 'Nome e feito são obrigatórios',
    });
  }


  const tarefa = tarefas.find((t) => t.nome === nome);


  if (!tarefa) {
    return res.status(404).json({
      erro: 'Tarefa não encontrada',
    });
  }


  tarefa.feito = feito;


  res.json(tarefa);
});


// Deletar tarefa
app.delete('/tarefas', (req, res) => {
  const { nome } = req.body;


  if (!nome) {
    return res.status(400).json({
      erro: 'Nome é obrigatório',
    });
  }


  const indice = tarefas.findIndex((t) => t.nome === nome);


  if (indice === -1) {
    return res.status(404).json({
      erro: 'Tarefa não encontrada',
    });
  }


  const removida = tarefas.splice(indice, 1);


  res.json({
    mensagem: 'Tarefa removida com sucesso',
    tarefa: removida[0],
  });
});


app.listen(3001, () => {
  console.log('Servidor rodando em http://localhost:3001');
});


