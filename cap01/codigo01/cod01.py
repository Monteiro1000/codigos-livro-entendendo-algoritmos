class BinarySearch():

  def search_iterative(self, list, item):
    #baixo e alto manter o controle de qual parte da lista que você vai procurar.
    low = 0
    high = len(list) - 1

    # Embora você não tenha reduzido a um elemento...
    while low <= high:
      #... verifique o elemento do meio
      mid = (low + high) // 2
      guess = list[mid]
      # Encontrou o item.
      if guess == item:
        return mid
       # O palpite foi muito alto.
      if guess > item:
        high = mid - 1
      #O palpite foi muito baixo.
      else:
        low = mid + 1

    # Item não existe
    return None

  def search_recursive(self, list, low, high, item):
    # Verifique caso base 
    if high >= low: 
  
        mid = (high + low) // 2
        guess = list[mid]
  
        # Se elemento está presente no próprio meio 
        if guess == item:
            return mid 
  
         # Se o elemento é menor do que o meio, então ele só pode 
        #esteja presente no subarray esquerdo 
        elif guess > item: 
            return self.search_recursive(list, low, mid - 1, item) 
  
        #Outse o elemento só pode estar presente no subarray direito 
        else: 
            return self.search_recursive(list, mid + 1, high, item) 
  
    else: 
        # Elemento não está presente na matriz
        return None 