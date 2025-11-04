import torch
import numpy as np

def main():
    print("Hello from pytorch-uv-test!")
    data = [[1, 2],[3, 4]]
    x_data = torch.tensor(data)
    np_array = np.array(data)
    x_np = torch.from_numpy(np_array)
    print(x_data)
    print(np_array)
    print(x_np)


if __name__ == "__main__":
    main()
