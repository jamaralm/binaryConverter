from django.shortcuts import render

def main_view(request):
    bytePhrase = ""
    if request.method == "POST":
        potencia = 32
        num_raw = request.POST.get("number", "").strip()

        try:
            actualNumber = int(num_raw)
            if actualNumber < 0:
                raise ValueError("negative")
        except Exception:
            actualNumber = None

        if actualNumber is not None:
            for i in range(potencia - 1, -1, -1):
                if pow(2, i) <= actualNumber:
                    bytePhrase += "1"
                    actualNumber -= pow(2, i)
                else:
                    if bytePhrase:
                        bytePhrase += "0"
        
        if bytePhrase == "":
                bytePhrase = "0"

    context = {
        "bytephrase": bytePhrase
    }

    return render(request, "app/index.html", context)
