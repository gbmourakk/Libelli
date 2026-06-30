const API_URL = 'http://localhost:5000/api/resumos';

document.getElementById('form-resumo').addEventListener('submit', salvarResumo);


async function carregarResumos(materiaId = 1) {
    const response = await fetch(`${API_URL}/materia/${materiaId}`);
    const resumos = await response.json();
    const container = document.getElementById('lista-resumos');
    container.innerHTML = '';

    resumos.forEach(r => {
        container.innerHTML += `
            <div class="card">
                <h4>${r.titulo}</h4>
                <p>${r.conteudo}</p>
                <button onclick="preencherFormulario(${r.id}, '${r.titulo}', '${r.conteudo}', ${r.materia_id})">Editar</button>
                <button onclick="excluirResumo(${r.id})">Excluir</button>
            </div>
        `;
    });
}

async function salvarResumo(e) {
    e.preventDefault();
    const id = document.getElementById('resumo-id').value;
    const titulo = document.getElementById('titulo').value;
    const conteudo = document.getElementById('conteudo').value;
    const materia_id = document.getElementById('materia-id').value;

    const payload = { titulo, conteudo, materia_id: parseInt(materia_id) };
    
    let response;
    if (id) {
        response = await fetch(`${API_URL}/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
    } else {
        
        response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
    }

    if (response.ok) {
        document.getElementById('form-resumo').reset();
        document.getElementById('resumo-id').value = '';
        carregarResumos(materia_id);
    }
}

function preencherFormulario(id, titulo, conteudo, materiaId) {
    document.getElementById('resumo-id').value = id;
    document.getElementById('titulo').value = titulo;
    document.getElementById('conteudo').value = conteudo;
    document.getElementById('materia-id').value = materiaId;
}


async function excluirResumo(id) {
    if (confirm("Tem certeza que deseja remover este resumo?")) {
        const response = await fetch(`${API_URL}/${id}`, { method: 'DELETE' });
        if (response.ok) {
            carregarResumos();
        }
    }
}


window.onload = () => carregarResumos(1);