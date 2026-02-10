from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json
import os

app = Flask(__name__)
CORS(app)  # Permite peticiones desde tu frontend

# Archivos para guardar datos (simulando base de datos)
CONTACTS_FILE = 'contacts.json'
PROJECTS_FILE = 'projects.json'
SKILLS_FILE = 'skills.json'

# ============================================
# FUNCIONES AUXILIARES
# ============================================

def load_data(filename):
    """Cargar datos desde archivo JSON"""
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_data(filename, data):
    """Guardar datos en archivo JSON"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def generate_id(items):
    """Generar un ID único"""
    if not items:
        return 1
    return max(item['id'] for item in items) + 1

# ============================================
# RUTAS - CONTACTO
# ============================================

@app.route('/')
def home():
    """Ruta principal"""
    return jsonify({
        'mensaje': '🚀 API REST - Portafolio Sebastian Pupo Castro',
        'version': '1.0',
        'endpoints': {
            'contacto': {
                'GET /api/contacto': 'Obtener todos los mensajes',
                'POST /api/contacto': 'Enviar nuevo mensaje',
                'DELETE /api/contacto/<id>': 'Eliminar mensaje'
            },
            'proyectos': {
                'GET /api/proyectos': 'Obtener todos los proyectos',
                'GET /api/proyectos/<id>': 'Obtener proyecto específico',
                'POST /api/proyectos': 'Crear nuevo proyecto',
                'PUT /api/proyectos/<id>': 'Actualizar proyecto',
                'DELETE /api/proyectos/<id>': 'Eliminar proyecto'
            },
            'habilidades': {
                'GET /api/habilidades': 'Obtener todas las habilidades',
                'POST /api/habilidades': 'Crear nueva habilidad',
                'PUT /api/habilidades/<id>': 'Actualizar habilidad',
                'DELETE /api/habilidades/<id>': 'Eliminar habilidad'
            },
            'estadisticas': {
                'GET /api/stats': 'Obtener estadísticas generales'
            }
        }
    })

@app.route('/api/contacto', methods=['GET'])
def get_contacts():
    """Obtener todos los mensajes de contacto"""
    contacts = load_data(CONTACTS_FILE)
    return jsonify({
        'success': True,
        'total': len(contacts),
        'data': contacts
    })

@app.route('/api/contacto', methods=['POST'])
def create_contact():
    """Crear un nuevo mensaje de contacto"""
    data = request.get_json()
    
    # Validación
    if not data.get('name') or not data.get('email') or not data.get('message'):
        return jsonify({
            'success': False,
            'error': 'Todos los campos son requeridos (name, email, message)'
        }), 400
    
    contacts = load_data(CONTACTS_FILE)
    
    new_contact = {
        'id': generate_id(contacts),
        'name': data['name'],
        'email': data['email'],
        'message': data['message'],
        'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'read': False
    }
    
    contacts.append(new_contact)
    save_data(CONTACTS_FILE, contacts)
    
    return jsonify({
        'success': True,
        'message': 'Mensaje enviado correctamente',
        'data': new_contact
    }), 201

@app.route('/api/contacto/<int:id>', methods=['DELETE'])
def delete_contact(id):
    """Eliminar un mensaje de contacto"""
    contacts = load_data(CONTACTS_FILE)
    contacts = [c for c in contacts if c['id'] != id]
    save_data(CONTACTS_FILE, contacts)
    
    return jsonify({
        'success': True,
        'message': 'Mensaje eliminado correctamente'
    })

# ============================================
# RUTAS - PROYECTOS
# ============================================

@app.route('/api/proyectos', methods=['GET'])
def get_projects():
    """Obtener todos los proyectos"""
    projects = load_data(PROJECTS_FILE)
    return jsonify({
        'success': True,
        'total': len(projects),
        'data': projects
    })

@app.route('/api/proyectos/<int:id>', methods=['GET'])
def get_project(id):
    """Obtener un proyecto específico"""
    projects = load_data(PROJECTS_FILE)
    project = next((p for p in projects if p['id'] == id), None)
    
    if not project:
        return jsonify({
            'success': False,
            'error': 'Proyecto no encontrado'
        }), 404
    
    return jsonify({
        'success': True,
        'data': project
    })

@app.route('/api/proyectos', methods=['POST'])
def create_project():
    """Crear un nuevo proyecto"""
    data = request.get_json()
    
    # Validación
    required = ['title', 'description', 'technologies']
    if not all(field in data for field in required):
        return jsonify({
            'success': False,
            'error': f'Campos requeridos: {", ".join(required)}'
        }), 400
    
    projects = load_data(PROJECTS_FILE)
    
    new_project = {
        'id': generate_id(projects),
        'title': data['title'],
        'description': data['description'],
        'technologies': data['technologies'],
        'github': data.get('github', ''),
        'demo': data.get('demo', ''),
        'image': data.get('image', ''),
        'created': datetime.now().strftime('%Y-%m-%d')
    }
    
    projects.append(new_project)
    save_data(PROJECTS_FILE, projects)
    
    return jsonify({
        'success': True,
        'message': 'Proyecto creado correctamente',
        'data': new_project
    }), 201

@app.route('/api/proyectos/<int:id>', methods=['PUT'])
def update_project(id):
    """Actualizar un proyecto"""
    data = request.get_json()
    projects = load_data(PROJECTS_FILE)
    
    project = next((p for p in projects if p['id'] == id), None)
    if not project:
        return jsonify({
            'success': False,
            'error': 'Proyecto no encontrado'
        }), 404
    
    # Actualizar campos
    project.update({
        'title': data.get('title', project['title']),
        'description': data.get('description', project['description']),
        'technologies': data.get('technologies', project['technologies']),
        'github': data.get('github', project.get('github', '')),
        'demo': data.get('demo', project.get('demo', '')),
        'image': data.get('image', project.get('image', '')),
        'updated': datetime.now().strftime('%Y-%m-%d')
    })
    
    save_data(PROJECTS_FILE, projects)
    
    return jsonify({
        'success': True,
        'message': 'Proyecto actualizado correctamente',
        'data': project
    })

@app.route('/api/proyectos/<int:id>', methods=['DELETE'])
def delete_project(id):
    """Eliminar un proyecto"""
    projects = load_data(PROJECTS_FILE)
    projects = [p for p in projects if p['id'] != id]
    save_data(PROJECTS_FILE, projects)
    
    return jsonify({
        'success': True,
        'message': 'Proyecto eliminado correctamente'
    })

# ============================================
# RUTAS - HABILIDADES
# ============================================

@app.route('/api/habilidades', methods=['GET'])
def get_skills():
    """Obtener todas las habilidades"""
    skills = load_data(SKILLS_FILE)
    return jsonify({
        'success': True,
        'total': len(skills),
        'data': skills
    })

@app.route('/api/habilidades', methods=['POST'])
def create_skill():
    """Crear una nueva habilidad"""
    data = request.get_json()
    
    if not data.get('name') or not data.get('level'):
        return jsonify({
            'success': False,
            'error': 'Campos requeridos: name, level'
        }), 400
    
    skills = load_data(SKILLS_FILE)
    
    new_skill = {
        'id': generate_id(skills),
        'name': data['name'],
        'level': data['level'],  # 0-100
        'category': data.get('category', 'general')
    }
    
    skills.append(new_skill)
    save_data(SKILLS_FILE, skills)
    
    return jsonify({
        'success': True,
        'message': 'Habilidad creada correctamente',
        'data': new_skill
    }), 201

@app.route('/api/habilidades/<int:id>', methods=['PUT'])
def update_skill(id):
    """Actualizar una habilidad"""
    data = request.get_json()
    skills = load_data(SKILLS_FILE)
    
    skill = next((s for s in skills if s['id'] == id), None)
    if not skill:
        return jsonify({
            'success': False,
            'error': 'Habilidad no encontrada'
        }), 404
    
    skill.update({
        'name': data.get('name', skill['name']),
        'level': data.get('level', skill['level']),
        'category': data.get('category', skill['category'])
    })
    
    save_data(SKILLS_FILE, skills)
    
    return jsonify({
        'success': True,
        'message': 'Habilidad actualizada correctamente',
        'data': skill
    })

@app.route('/api/habilidades/<int:id>', methods=['DELETE'])
def delete_skill(id):
    """Eliminar una habilidad"""
    skills = load_data(SKILLS_FILE)
    skills = [s for s in skills if s['id'] != id]
    save_data(SKILLS_FILE, skills)
    
    return jsonify({
        'success': True,
        'message': 'Habilidad eliminada correctamente'
    })

# ============================================
# RUTAS - ESTADÍSTICAS
# ============================================

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Obtener estadísticas generales"""
    contacts = load_data(CONTACTS_FILE)
    projects = load_data(PROJECTS_FILE)
    skills = load_data(SKILLS_FILE)
    
    return jsonify({
        'success': True,
        'data': {
            'total_messages': len(contacts),
            'unread_messages': sum(1 for c in contacts if not c.get('read', False)),
            'total_projects': len(projects),
            'total_skills': len(skills),
            'last_message': contacts[-1] if contacts else None,
            'recent_projects': projects[-3:] if projects else []
        }
    })

# ============================================
# MANEJO DE ERRORES
# ============================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint no encontrado'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': 'Error interno del servidor'
    }), 500

# ============================================
# EJECUTAR APLICACIÓN
# ============================================

if __name__ == '__main__':
    print('🚀 API REST Iniciada')
    print('📍 Servidor: http://localhost:5000')
    print('📖 Documentación: http://localhost:5000/')
    app.run(debug=True, port=5000)