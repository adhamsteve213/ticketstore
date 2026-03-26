<template>
  <div class="checkout-page">
    <h1 class="page-title">Checkout</h1>

    <div v-if="cartStore.items.length === 0" class="empty-cart">
      <p class="empty-text">Your cart is empty</p>
    </div>

    <div v-else class="checkout-grid">
      <div class="form-section">
        <div class="form-card">
          <h2 class="form-title">Billing Information</h2>
          <form @submit.prevent="handleCheckout" class="checkout-form">
            <div class="form-row">
              <div class="form-group">
                <label class="label">First Name</label>
                <input
                  v-model="form.FirstName"
                  type="text"
                  required
                  class="input"
                />
              </div>
              <div class="form-group">
                <label class="label">Last Name</label>
                <input
                  v-model="form.LastName"
                  type="text"
                  required
                  class="input"
                />
              </div>
            </div>

            <div class="form-group">
              <label class="label">Address</label>
              <input
                v-model="form.Address"
                type="text"
                required
                class="input"
              />
            </div>

            <div class="form-row">
              <div class="form-group">
                <label class="label">City</label>
                <input v-model="form.City" type="text" required class="input" />
              </div>
              <div class="form-group">
                <label class="label">Phone Number</label>
                <input
                  v-model="form.PhoneNumber"
                  type="tel"
                  required
                  class="input"
                />
              </div>
            </div>

            <div class="form-group">
              <label class="label">Payment Method</label>
              <div class="payment-options">
                <label
                  :class="[
                    'payment-option',
                    form.payment_method === 'credit_card' ? 'selected' : '',
                  ]"
                >
                  <input
                    v-model="form.payment_method"
                    type="radio"
                    value="credit_card"
                    class="radio"
                  />
                  <div class="payment-icon">💳</div>
                  <span>Credit Card</span>
                </label>
                <label
                  :class="[
                    'payment-option',
                    form.payment_method === 'cash' ? 'selected' : '',
                  ]"
                >
                  <input
                    v-model="form.payment_method"
                    type="radio"
                    value="cash"
                    class="radio"
                  />
                  <div class="payment-icon">💵</div>
                  <span>Cash on Delivery</span>
                </label>
              </div>
            </div>

            <div
              v-if="form.payment_method === 'credit_card'"
              class="credit-card-section"
            >
              <div class="credit-card-preview">
                <div class="card-chip"></div>
                <div class="card-number-display">
                  {{
                    formatCardNumber(form.card_number) || "•••• •••• •••• ••••"
                  }}
                </div>
                <div class="card-bottom">
                  <div class="card-holder">
                    <span class="card-label">Card Holder</span>
                    <span class="card-value"
                      >{{ form.FirstName || "YOUR NAME" }}
                      {{ form.LastName }}</span
                    >
                  </div>
                  <div class="card-expiry-display">
                    <span class="card-label">Expires</span>
                    <span class="card-value">{{
                      form.card_expiry || "MM/YY"
                    }}</span>
                  </div>
                </div>
                <div class="card-brand">
                  <span v-if="getCardBrand(form.card_number) === 'visa'"
                    >VISA</span
                  >
                  <span
                    v-else-if="getCardBrand(form.card_number) === 'mastercard'"
                    >MasterCard</span
                  >
                  <span v-else-if="getCardBrand(form.card_number) === 'amex'"
                    >AMEX</span
                  >
                  <span v-else>CARD</span>
                </div>
              </div>

              <div class="card-inputs">
                <div class="form-group">
                  <label class="label">Card Number</label>
                  <div class="card-input-wrapper">
                    <input
                      v-model="form.card_number"
                      type="text"
                      placeholder="1234 5678 9012 3456"
                      class="input card-input"
                      maxlength="19"
                      @input="formatCardInput"
                    />
                    <span class="card-icon">💳</span>
                  </div>
                </div>
                <div class="form-row">
                  <div class="form-group">
                    <label class="label">Expiry Date</label>
                    <input
                      v-model="form.card_expiry"
                      type="text"
                      placeholder="MM/YY"
                      class="input"
                      maxlength="5"
                      @input="formatExpiryInput"
                    />
                  </div>
                  <div class="form-group">
                    <label class="label">CVV</label>
                    <div class="cvv-wrapper">
                      <input
                        v-model="form.card_cvv"
                        type="password"
                        placeholder="•••"
                        class="input"
                        maxlength="4"
                      />
                      <span
                        class="cvv-hint"
                        title="3 or 4 digit security code on the back of your card"
                        >?</span
                      >
                    </div>
                  </div>
                </div>
              </div>

              <div class="secure-badge">
                <span class="lock-icon">🔒</span>
                <span>Your payment info is secure and encrypted</span>
              </div>
            </div>

            <div v-if="error" class="error-text">{{ error }}</div>

            <button type="submit" :disabled="loading" class="submit-btn">
              {{
                loading
                  ? "Processing..."
                  : `Pay $${(cartStore.totalPrice + 5).toFixed(2)}`
              }}
            </button>
          </form>
        </div>
      </div>

      <div class="summary-section">
        <div class="summary-card">
          <h2 class="summary-title">Order Summary</h2>
          <div class="order-items">
            <div
              v-for="item in cartStore.items"
              :key="item.ticket.id"
              class="order-item"
            >
              <span>{{ item.ticket.title }} x{{ item.quantity }}</span>
              <span>${{ (item.ticket.price * item.quantity).toFixed(2) }}</span>
            </div>
          </div>
          <div class="summary-totals">
            <div class="summary-line">
              <span>Subtotal</span
              ><span>${{ cartStore.totalPrice.toFixed(2) }}</span>
            </div>
            <div class="summary-line">
              <span>Service Fee</span><span>$5.00</span>
            </div>
            <div class="summary-total">
              <span>Total</span
              ><span class="total-price"
                >${{ (cartStore.totalPrice + 5).toFixed(2) }}</span
              >
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const router = useRouter();
const cartStore = useCartStore();
const authStore = useAuthStore();
const { apiFetch } = useApi();

const loading = ref(false);
const error = ref("");

const form = reactive({
  FirstName: "",
  LastName: "",
  Address: "",
  City: "",
  PhoneNumber: "",
  payment_method: "credit_card",
  card_number: "",
  card_expiry: "",
  card_cvv: "",
});

// Format card number with spaces
const formatCardNumber = (value) => {
  if (!value) return "";
  return value
    .replace(/\s/g, "")
    .replace(/(.{4})/g, "$1 ")
    .trim();
};

// Format card input as user types
const formatCardInput = (e) => {
  let value = e.target.value.replace(/\D/g, "");
  value = value.substring(0, 16);
  form.card_number = value.replace(/(.{4})/g, "$1 ").trim();
};

// Format expiry input
const formatExpiryInput = (e) => {
  let value = e.target.value.replace(/\D/g, "");
  if (value.length >= 2) {
    value = value.substring(0, 2) + "/" + value.substring(2, 4);
  }
  form.card_expiry = value;
};

// Detect card brand
const getCardBrand = (number) => {
  if (!number) return "";
  const cleaned = number.replace(/\s/g, "");
  if (cleaned.startsWith("4")) return "visa";
  if (/^5[1-5]/.test(cleaned) || /^2[2-7]/.test(cleaned)) return "mastercard";
  if (/^3[47]/.test(cleaned)) return "amex";
  return "";
};

const handleCheckout = async () => {
  if (!authStore.isAuthenticated) {
    error.value = "Please login to checkout";
    return;
  }
  loading.value = true;
  error.value = "";
  try {
    const orderData = {
      FirstName: form.FirstName,
      LastName: form.LastName,
      Address: form.Address,
      City: form.City,
      PhoneNumber: form.PhoneNumber,
      payment_method: form.payment_method,
      total_price: cartStore.totalPrice + 5,
      items: cartStore.items.map((item) => ({
        ticket: item.ticket.id,
        quantity: item.quantity,
      })),
    };
    if (form.payment_method === "credit_card") {
      orderData.card_number = form.card_number;
      orderData.card_expiry = form.card_expiry;
      orderData.card_cvv = form.card_cvv;
    }
    await apiFetch("/checkout/", { method: "POST", body: orderData });
    cartStore.clearCart();
    router.push("/orders");
  } catch (e) {
    error.value = e.data?.detail || "Checkout failed. Please try again.";
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.checkout-page {
  max-width: 56rem;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}
.page-title {
  font-size: 1.875rem;
  font-weight: bold;
  color: #111827;
}
.empty-cart {
  text-align: center;
  padding: 3rem;
  background-color: white;
  border-radius: 1rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}
.empty-text {
  color: #6b7280;
  font-size: 1.125rem;
}
.checkout-grid {
  display: grid;
  gap: 1.5rem;
}
@media (min-width: 1024px) {
  .checkout-grid {
    grid-template-columns: 2fr 1fr;
  }
}
.form-section {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}
.form-card {
  background-color: white;
  border-radius: 0.75rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
}
.form-title {
  font-size: 1.25rem;
  font-weight: bold;
  color: #111827;
  margin-bottom: 1rem;
}
.checkout-form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
.form-row {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
}
.form-group {
  display: flex;
  flex-direction: column;
}
.label {
  font-size: 0.875rem;
  font-weight: 500;
  color: #374151;
  margin-bottom: 0.25rem;
}
.input {
  width: 100%;
  padding: 0.5rem 1rem;
  border: 1px solid #d1d5db;
  border-radius: 0.5rem;
  transition: all 0.3s;
}
.input:focus {
  outline: none;
  box-shadow: 0 0 0 2px #a855f7;
}
.payment-options {
  display: flex;
  gap: 1rem;
}
.payment-option {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem;
  border: 2px solid #e5e7eb;
  border-radius: 0.75rem;
  cursor: pointer;
  transition: all 0.3s;
  background: white;
}
.payment-option:hover {
  border-color: #a855f7;
  background-color: #faf5ff;
}
.payment-option.selected {
  border-color: #9333ea;
  background: linear-gradient(135deg, #faf5ff 0%, #f3e8ff 100%);
  box-shadow: 0 4px 12px rgba(147, 51, 234, 0.15);
}
.payment-option .radio {
  display: none;
}
.payment-icon {
  font-size: 1.5rem;
}
.credit-card-section {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  padding: 1.5rem;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border-radius: 1rem;
  border: 1px solid #e2e8f0;
}
.credit-card-preview {
  position: relative;
  width: 100%;
  max-width: 380px;
  aspect-ratio: 1.586;
  margin: 0 auto;
  padding: 1.5rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
  border-radius: 1rem;
  box-shadow: 0 20px 40px rgba(102, 126, 234, 0.4);
  color: white;
  font-family: "Courier New", monospace;
  overflow: hidden;
}
.credit-card-preview::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.05'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
  opacity: 0.5;
}
.card-chip {
  width: 50px;
  height: 40px;
  background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 100%);
  border-radius: 6px;
  margin-bottom: 1.5rem;
  position: relative;
}
.card-chip::after {
  content: "";
  position: absolute;
  top: 50%;
  left: 5px;
  right: 5px;
  height: 1px;
  background: rgba(0, 0, 0, 0.2);
}
.card-number-display {
  font-size: 1.4rem;
  letter-spacing: 3px;
  margin-bottom: 1.5rem;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3);
  position: relative;
}
.card-bottom {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  position: relative;
}
.card-label {
  display: block;
  font-size: 0.6rem;
  text-transform: uppercase;
  opacity: 0.7;
  margin-bottom: 0.25rem;
}
.card-value {
  font-size: 0.9rem;
  text-transform: uppercase;
  letter-spacing: 1px;
}
.card-brand {
  position: absolute;
  top: 1rem;
  right: 1.5rem;
  font-size: 1.25rem;
  font-weight: bold;
  font-style: italic;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3);
}
.card-inputs {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
.card-input-wrapper {
  position: relative;
}
.card-input {
  padding-right: 3rem !important;
}
.card-icon {
  position: absolute;
  right: 1rem;
  top: 50%;
  transform: translateY(-50%);
  font-size: 1.25rem;
}
.cvv-wrapper {
  position: relative;
}
.cvv-hint {
  position: absolute;
  right: 0.75rem;
  top: 50%;
  transform: translateY(-50%);
  width: 1.25rem;
  height: 1.25rem;
  background: #9333ea;
  color: white;
  border-radius: 50%;
  font-size: 0.75rem;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: help;
}
.secure-badge {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.75rem;
  background: #ecfdf5;
  border: 1px solid #a7f3d0;
  border-radius: 0.5rem;
  color: #047857;
  font-size: 0.875rem;
}
.lock-icon {
  font-size: 1rem;
}
.error-text {
  color: #dc2626;
  font-size: 0.875rem;
}
.submit-btn {
  width: 100%;
  padding: 0.75rem;
  background: linear-gradient(to right, #9333ea, #4f46e5);
  color: white;
  border-radius: 0.5rem;
  font-weight: 600;
  transition: all 0.3s;
}
.submit-btn:hover:not(:disabled) {
  background: linear-gradient(to right, #7c3aed, #4338ca);
  transform: scale(1.02);
}
.submit-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}
.summary-section {
  position: sticky;
  top: 1.5rem;
}
.summary-card {
  background-color: white;
  border-radius: 0.75rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
}
.summary-title {
  font-size: 1.25rem;
  font-weight: bold;
  color: #111827;
  margin-bottom: 1rem;
}
.order-items {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  padding-bottom: 1rem;
  border-bottom: 1px solid #e5e7eb;
}
.order-item {
  display: flex;
  justify-content: space-between;
  color: #374151;
  font-size: 0.875rem;
}
.summary-totals {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  padding-top: 1rem;
}
.summary-line {
  display: flex;
  justify-content: space-between;
  color: #374151;
}
.summary-total {
  display: flex;
  justify-content: space-between;
  font-weight: bold;
  font-size: 1.125rem;
  padding-top: 0.5rem;
  border-top: 1px solid #e5e7eb;
}
.total-price {
  color: #9333ea;
}
</style>
