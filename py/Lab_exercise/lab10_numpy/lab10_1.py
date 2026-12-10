import numpy as np
a = np.arange(1000)
print("dtype:",a.dtype)
print("shape:",a.shape)
print("ndim:",a.ndim)
print("itemsize:",a.itemsize)
print("nbytes:",a.nbytes)

b = np.arange(1000,dtype=np.int16)
print("\nint16 itemsize:",b.itemsize)
print("int16 nbytes:",b.nbytes)
print("memory reduction:",f"{(1-b.nbytes/a.nbytes)*100:.1f}%")

identity=np.identity(4)
random_matrix=np.random.randint(-10,11,size=(4,4))
print("\nIdentity matrix:\n",identity)
print("Random matrix:\n",random_matrix)

row=np.array([[10, 20, 30]])
repeated=np.repeat(row, 3, axis=0)
print("\nRepeated array:\n",repeated)