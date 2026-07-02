function updatePrices() {
    axios.get("/prices", {params: { t: new Date().getTime()}})
    .then(response => {
        const prices = response.data;
        for (let key in prices) {
            const priceElement = document.getElementById(`price-${key}`);
            if (priceElement){
                priceElement.innerText = "£ " + prices[key].gbp.toFixed(2);
            }
        }
    })
    .catch(error => console.error("Error fetching prices:", error));
}

updatePrices();

setInterval(updatePrices, 5000);
