<template>
  <div class="contact-page">
    <h1 class="page-title">Contact Us</h1>

    <div class="contact-grid">
      <div class="info-card">
        <h2 class="card-title">Get in Touch</h2>
        <div class="contact-items">
          <div class="contact-item">
            <div class="contact-icon">📧</div>
            <div class="contact-content">
              <h3 class="contact-label">Email</h3>
              <p class="contact-value">support@ticketstore.com</p>
            </div>
          </div>
          <div class="contact-item">
            <div class="contact-icon">📞</div>
            <div class="contact-content">
              <h3 class="contact-label">Phone</h3>
              <p class="contact-value">+1 (555) 123-4567</p>
            </div>
          </div>
          <div class="contact-item">
            <div class="contact-icon">📍</div>
            <div class="contact-content">
              <h3 class="contact-label">Address</h3>
              <p class="contact-value">
                123 Event Street<br />New York, NY 10001
              </p>
            </div>
          </div>
          <div class="contact-item">
            <div class="contact-icon">⏰</div>
            <div class="contact-content">
              <h3 class="contact-label">Business Hours</h3>
              <p class="contact-value">
                Monday - Friday: 9AM - 6PM<br />Saturday - Sunday: 10AM - 4PM
              </p>
            </div>
          </div>
        </div>
      </div>

      <div class="form-card">
        <h2 class="card-title">Send us a Message</h2>
        <form @submit.prevent="handleSubmit" class="contact-form">
          <div class="form-group">
            <label class="label">Name</label>
            <input v-model="form.name" type="text" required class="input" />
          </div>
          <div class="form-group">
            <label class="label">Email</label>
            <input v-model="form.email" type="email" required class="input" />
          </div>
          <div class="form-group">
            <label class="label">Message</label>
            <textarea
              v-model="form.message"
              rows="5"
              required
              class="textarea"
            ></textarea>
          </div>
          <div v-if="success" class="success-text">
            Message sent successfully!
          </div>
          <button type="submit" :disabled="loading" class="submit-btn">
            {{ loading ? "Sending..." : "Send Message" }}
          </button>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
const loading = ref(false);
const success = ref(false);
const form = reactive({ name: "", email: "", message: "" });

const handleSubmit = async () => {
  loading.value = true;
  await new Promise((resolve) => setTimeout(resolve, 1000));
  success.value = true;
  form.name = "";
  form.email = "";
  form.message = "";
  loading.value = false;
  setTimeout(() => (success.value = false), 3000);
};
</script>

<style scoped>
.contact-page {
  max-width: 56rem;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 2rem;
}
.page-title {
  font-size: 2.25rem;
  font-weight: bold;
  color: #111827;
}
.contact-grid {
  display: grid;
  gap: 2rem;
}
@media (min-width: 768px) {
  .contact-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
.info-card,
.form-card {
  background-color: white;
  border-radius: 1rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  padding: 2rem;
}
.card-title {
  font-size: 1.5rem;
  font-weight: bold;
  color: #111827;
  margin-bottom: 1.5rem;
}
.contact-items {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
.contact-item {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
}
.contact-icon {
  width: 3rem;
  height: 3rem;
  background-color: #f3e8ff;
  border-radius: 0.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
  flex-shrink: 0;
}
.contact-content {
  display: flex;
  flex-direction: column;
}
.contact-label {
  font-weight: 600;
  color: #111827;
}
.contact-value {
  color: #4b5563;
}
.contact-form {
  display: flex;
  flex-direction: column;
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
.input,
.textarea {
  width: 100%;
  padding: 0.5rem 1rem;
  border: 1px solid #d1d5db;
  border-radius: 0.5rem;
  transition: all 0.3s;
}
.input:focus,
.textarea:focus {
  outline: none;
  box-shadow: 0 0 0 2px #a855f7;
}
.textarea {
  resize: vertical;
  min-height: 8rem;
}
.success-text {
  color: #16a34a;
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
</style>
