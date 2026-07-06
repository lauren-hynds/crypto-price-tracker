function updatePrices() {
    axios.get("/prices", {params: { t: new Date().getTime()}})
    .then(response => {
        const prices = response.data;
        for (let key in prices) {
            const priceElement = document.getElementById(`price-${key}`);
            if (priceElement){
                priceElement.innerHTML = `£ ${prices[key].gbp.toFixed(2)} <span>${prices[key].change}%</span>`;
                const change = prices[key].change;
                priceElement.innerHTML = `£ ${prices[key].gbp.toFixed(2)} <span>${change}%</span>`;
                priceElement.style.color = change >= 0 ? "green" : "red";

                const oldValue = priceElement.dataset.value;
                const newValue = prices[key].gbp;

                if (oldValue && oldValue !== newValue.toString()) {
                    priceElement.classList.add("flash");
                    setTimeout(() => priceElement.classList.remove("flash"), 300);
                }
                priceElement.dataset.value = newValue;
            }
        }
    })
    .catch(error => console.error("Error fetching prices:", error));
}

updatePrices();

setInterval(updatePrices, 5000);
