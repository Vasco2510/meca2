
# Como aprneder el codigo:

## Enuncialo por pasos (seudo codiog. No preocues por las funciones.)
## 2. Entiende el modelo de la caja negra. (que entra y que sale)
# Rompe para saber que pasa con cada cambio (esto permite que no overfiees y ganes understanding)

# Pregunta 2: Trie hashing
def Buscar_KNN_RTree(Raiz, PuntoQ, K):
    ListaResultados = []
    ColaPrioridad = MinPriorityQueue()
    
    ColaPrioridad.push(Raiz, 0)
    
    while not ColaPrioridad.empty() and len(ListaResultados) < K:
        elemento, d_actual = ColaPrioridad.pop()
        
        if es_punto(elemento):
            ListaResultados.append(elemento)
        else:
            for hijo in elemento.hijos:
                if es_hoja(elemento):
                    d_hijo = distancia_euclidiana(PuntoQ, hijo)
                else:
                    d_hijo = MINDIST(PuntoQ, hijo.MBR)
                
                ColaPrioridad.push(hijo, d_hijo)
                
    return ListaResultados
