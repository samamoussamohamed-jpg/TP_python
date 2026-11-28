Partie E — Questions.
1. J'ai utilisé sorted. Il crée une nouvelle liste triée et ne touche pas au stock d'origine, comme l'énoncé le demande. Avec sort, le stock lui-même aurait été réorganisé, et la fonction aurait renvoyé None au lieu d'une liste.

 2. Oui. vendre change directement la liste stock de l'appelant, car la fonction travaille sur la même liste, pas sur une copie. La docstring l'indique : « Cette fonction MODIFIE le stock reçu ».