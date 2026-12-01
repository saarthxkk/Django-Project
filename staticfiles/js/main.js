function scrollTrack(trackId, distance) {
    var track = document.getElementById(trackId);
    if (track) {
        track.scrollBy({ left: distance, behavior: 'smooth' });
    }
}

function jumpToCity(urlValue) {
    if (urlValue) {
        window.location.href = urlValue;
    }
}

function updateOrderTotal(unitPrice) {
    var qtyInput = document.getElementById('qty-input');
    var itemTotalEl = document.getElementById('item-total');
    var grandTotalEl = document.getElementById('grand-total');
    if (!qtyInput || !itemTotalEl || !grandTotalEl) {
        return;
    }
    var qty = parseInt(qtyInput.value, 10);
    if (isNaN(qty) || qty < 1) {
        qty = 1;
    }
    var subTotal = unitPrice * qty;
    var grandTotal = subTotal + 30;
    itemTotalEl.textContent = '₹' + subTotal;
    grandTotalEl.textContent = '₹' + grandTotal;
}
