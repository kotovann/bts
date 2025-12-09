# Выполните
```
uv init

uv sync
```

# Работа методов
```
tree = BinarySearchTree()
```

insert(key, value) - вставка элемента
```
tree.insert(10, "A")
tree.insert(5, "B")
tree.insert(20, "C")
```
search(key) - поиск элемента
```
node = tree.search(1)
node = tree.search(10)
```

height() - высота дерева
```
tree.height()
```

is_balanced() - проверка сбалансированности
```
tree.is_balanced()
```
