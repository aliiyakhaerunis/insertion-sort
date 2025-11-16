from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    steps = []
    explanations = []
    if request.method == 'POST':
        arr = list(map(int, request.form['array'].split(',')))
        sorted_arr, steps, explanations = insertion_sort(list(arr))
        return render_template('index.html', array=arr, sorted_array=sorted_arr, steps=steps, explanations=explanations)
    return render_template('index.html')

def insertion_sort(arr):
    states = []
    explanations =[]
    states.append(arr[:])
    explanations.append("Kondisi awal")
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        explanations.append(f"Membandingkan elemen {key} sebagai kunci")
        while j >=0 and key < arr[j] :
                arr[j+1] = arr[j]
                explanations.append(f"menggeser elemen {arr[j+1]} ke posisi {j+2}")
                j -= 1
        arr[j+1] = key
        explanations.append(f"Menempatkan kunci {key} pada posisi {j + 1}")
        states.append(arr[:])
    return arr, states, explanations

@app.context_processor
def utility_processor():
    return dict(zip=zip)
if __name__ == '__main__':
    app.run(debug=True)