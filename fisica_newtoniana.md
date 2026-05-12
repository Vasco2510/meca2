1. Extendible Hashing
Estructuras
GLOBAL-DEPTH D

DIRECTORY[0 ... 2^D - 1]

BUCKET:
    keys
    localDepth
SEARCH-EXTENDIBLE-HASH
EXTENDIBLE-HASH-SEARCH(T, k)

1   h ← HASH(k)
2   i ← LAST-BITS(h, T.D)
3   B ← T.DIRECTORY[i]

4   for each key in B.keys
5       if key = k
6           return key

7   return NIL
Idea importante
LAST-BITS(h, D)

significa:

tomar los últimos D bits del hash.

INSERT-EXTENDIBLE-HASH
EXTENDIBLE-HASH-INSERT(T, k)

1   h ← HASH(k)
2   i ← LAST-BITS(h, T.D)
3   B ← T.DIRECTORY[i]

4   if B is not full
5       INSERT k into B
6       return

7   SPLIT-BUCKET(T, B)

8   EXTENDIBLE-HASH-INSERT(T, k)
Observación importante

Después del split:

reinserta

porque el bucket correcto puede haber cambiado.

SPLIT-BUCKET

Este es el núcleo del algoritmo.

SPLIT-BUCKET(T, B)

1   if B.localDepth = T.D
2       DOUBLE-DIRECTORY(T)

3   B1 ← new bucket
4   B2 ← new bucket

5   B1.localDepth ← B.localDepth + 1
6   B2.localDepth ← B.localDepth + 1

7   REDISTRIBUTE-POINTERS(T, B, B1, B2)

8   for each key in B.keys
9       REINSERT(T, key)

10  delete B
DOUBLE-DIRECTORY
DOUBLE-DIRECTORY(T)

1   oldSize ← 2^T.D

2   for i ← 0 to oldSize - 1
3       T.DIRECTORY[i + oldSize] ← T.DIRECTORY[i]

4   T.D ← T.D + 1
REMOVE-EXTENDIBLE-HASH
EXTENDIBLE-HASH-DELETE(T, k)

1   h ← HASH(k)
2   i ← LAST-BITS(h, T.D)
3   B ← T.DIRECTORY[i]

4   REMOVE k from B

5   if B can merge
6       MERGE-BUCKETS(T, B)
2. Linear Hashing
Estructuras
LEVEL i
SPLIT-POINTER p

BUCKETS
Idea fundamental

Linear Hashing usa:

h_i(k) = k mod (2^i * N)

y progresivamente:

h_{i+1}(k)
SEARCH-LINEAR-HASH
LINEAR-HASH-SEARCH(T, k)

1   b ← HASH(k, T.i)

2   if b < T.p
3       b ← HASH(k, T.i + 1)

4   B ← T.BUCKET[b]

5   for each key in B
6       if key = k
7           return key

8   return NIL
Explicación clave

Si:

b < p

significa:

ese bucket ya fue dividido.

Entonces debes usar:

nivel siguiente
INSERT-LINEAR-HASH
LINEAR-HASH-INSERT(T, k)

1   b ← HASH(k, T.i)

2   if b < T.p
3       b ← HASH(k, T.i + 1)

4   INSERT k into T.BUCKET[b]

5   if bucket overflow occurs
6       SPLIT(T)
SPLIT-LINEAR-HASH

Este es el corazón de Linear Hashing.

SPLIT(T)

1   B ← T.BUCKET[T.p]

2   Bnew ← new bucket

3   for each key in B
4       b ← HASH(key, T.i + 1)

5       if b ≠ T.p
6           MOVE key to Bnew

7   T.p ← T.p + 1

8   if T.p = 2^T.i
9       T.p ← 0
10      T.i ← T.i + 1
Idea crítica

Los splits son:

secuenciales

NO ocurren sobre el bucket que overfloweó necesariamente.

DELETE-LINEAR-HASH
LINEAR-HASH-DELETE(T, k)

1   b ← FIND-BUCKET(T, k)

2   REMOVE k from T.BUCKET[b]
3. Trie Hashing
Estructuras
TRIE-NODE:
    left
    right

BUCKET:
    keys
    prefix
SEARCH-TRIE-HASH
TRIE-HASH-SEARCH(T, k)

1   h ← BINARY(HASH(k))

2   x ← T.root
3   d ← 0

4   while x is an internal node
5       if h[d] = 0
6           x ← x.left
7       else
8           x ← x.right

9       d ← d + 1

10  for each key in x.keys
11      if key = k
12          return key

13  return NIL
Idea crítica

El trie consume:

bits progresivamente
INSERT-TRIE-HASH
TRIE-HASH-INSERT(T, k)

1   h ← BINARY(HASH(k))

2   x ← T.root
3   d ← 0

4   while x is an internal node
5       if h[d] = 0
6           x ← x.left
7       else
8           x ← x.right

9       d ← d + 1

10  if x is not full
11      INSERT k into x
12      return

13  SPLIT-TRIE-BUCKET(T, x)

14  TRIE-HASH-INSERT(T, k)
SPLIT-TRIE-BUCKET
SPLIT-TRIE-BUCKET(T, B)

1   B0 ← new bucket
2   B1 ← new bucket

3   d ← LENGTH(B.prefix)

4   for each key in B.keys
5       h ← BINARY(HASH(key))

6       if h[d] = 0
7           INSERT key into B0
8       else
9           INSERT key into B1

10  replace B with internal node

11  internal.left ← B0
12  internal.right ← B1
DELETE-TRIE-HASH
TRIE-HASH-DELETE(T, k)

1   B ← FIND-BUCKET(T, k)

2   REMOVE k from B

3   if merge is possible
4       COMPRESS-TRIE(T)
4. B-Tree
SEARCH-BTREE
B-TREE-SEARCH(x, k)

1   i ← 1

2   while i ≤ x.n and k > x.key[i]
3       i ← i + 1

4   if i ≤ x.n and k = x.key[i]
5       return (x, i)

6   if x.leaf
7       return NIL

8   return B-TREE-SEARCH(x.child[i], k)
B-TREE-INSERT
B-TREE-INSERT(T, k)

1   r ← T.root

2   if r is full
3       s ← new node
4       T.root ← s
5       s.leaf ← FALSE
6       s.child[1] ← r

7       B-TREE-SPLIT-CHILD(s, 1)

8       B-TREE-INSERT-NONFULL(s, k)

9   else
10      B-TREE-INSERT-NONFULL(r, k)
B-TREE-SPLIT-CHILD
B-TREE-SPLIT-CHILD(x, i)

1   y ← x.child[i]
2   z ← new node

3   move upper half of y into z

4   promote median key into x

5   adjust child pointers
DELETE-BTREE

CLRS tiene un algoritmo MUY largo.

La idea principal:

garantizar mínimo de claves
redistribuir o fusionar antes de bajar
5. R-Tree
Idea importante

R-Tree maneja:

Minimum Bounding Rectangles (MBR)
SEARCH-RTREE
R-TREE-SEARCH(x, R)

1   if x is leaf
2       for each entry e in x
3           if e intersects R
4               output e

5   else
6       for each child c in x
7           if c.MBR intersects R
8               R-TREE-SEARCH(c, R)
INSERT-RTREE
R-TREE-INSERT(T, e)

1   L ← CHOOSE-LEAF(T.root, e)

2   INSERT e into L

3   if L overflows
4       SPLIT-NODE(L)

5   ADJUST-TREE(L)
CHOOSE-LEAF
CHOOSE-LEAF(x, e)

1   if x is leaf
2       return x

3   choose child requiring minimum enlargement

4   return CHOOSE-LEAF(child, e)
SPLIT-NODE
SPLIT-NODE(N)

1   partition entries into two groups

2   minimize overlap area

3   create two nodes
DELETE-RTREE
R-TREE-DELETE(T, e)

1   L ← FIND-LEAF(T.root, e)

2   REMOVE e from L

3   CONDENSE-TREE(L)
6. Archivo Secuencial
SEARCH-SEQUENTIAL-FILE
SEQUENTIAL-SEARCH(F, k)

1   scan records sequentially

2   if record.key = k
3       return record

4   return NIL
INSERT-SEQUENTIAL-FILE
SEQUENTIAL-INSERT(F, r)

1   find correct sorted position

2   insert r

3   shift subsequent records
DELETE-SEQUENTIAL-FILE
SEQUENTIAL-DELETE(F, k)

1   locate record

2   mark as deleted