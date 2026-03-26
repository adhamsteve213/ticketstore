<template>
  <footer class="footer">
    <div class="footer-content">
      <div class="footer-grid">
        <div class="footer-section">
          <h3 class="footer-brand">TicketStore</h3>
          <p class="footer-desc">
            Your premium destination for event tickets worldwide.
          </p>
        </div>

        <div class="footer-section">
          <h4 class="footer-title">Quick Links</h4>
          <ul class="footer-links">
            <li><NuxtLink to="/" class="footer-link">Home</NuxtLink></li>
            <li>
              <NuxtLink to="/tickets" class="footer-link">Tickets</NuxtLink>
            </li>
            <li><NuxtLink to="/about" class="footer-link">About</NuxtLink></li>
            <li>
              <NuxtLink to="/contact" class="footer-link">Contact</NuxtLink>
            </li>
          </ul>
        </div>

        <div class="footer-section">
          <h4 class="footer-title">Support</h4>
          <ul class="footer-links">
            <li>Help Center</li>
            <li>Privacy Policy</li>
            <li>Terms of Service</li>
            <li>Refund Policy</li>
          </ul>
        </div>

        <div class="footer-section">
          <h4 class="footer-title">Contact</h4>
          <ul class="footer-links">
            <li>📧 support@ticketstore.com</li>
            <li>📞 +1 (555) 123-4567</li>
            <li>📍 123 Event Street, NY 10001</li>
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        <p>
          &copy; {{ new Date().getFullYear() }} TicketStore. All rights
          reserved.
        </p>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.footer {
  background: linear-gradient(to right, #111827, #1f2937);
  color: white;
  margin-top: auto;
}

.footer-content {
  max-width: 80rem;
  margin: 0 auto;
  padding: 3rem 1rem;
}

.footer-grid {
  display: grid;
  grid-template-columns: repeat(1, 1fr);
  gap: 2rem;
}

@media (min-width: 768px) {
  .footer-grid {
    grid-template-columns: repeat(4, 1fr);
  }
}

.footer-section {
  display: flex;
  flex-direction: column;
}

.footer-brand {
  font-size: 1.25rem;
  font-weight: bold;
  margin-bottom: 1rem;
  color: #c084fc;
}

.footer-desc {
  color: #9ca3af;
}

.footer-title {
  font-weight: 600;
  margin-bottom: 1rem;
}

.footer-links {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  color: #9ca3af;
}

.footer-link {
  color: #9ca3af;
  transition: color 0.3s;
}

.footer-link:hover {
  color: #c084fc;
}

.footer-bottom {
  border-top: 1px solid #374151;
  margin-top: 2rem;
  padding-top: 2rem;
  text-align: center;
  color: #9ca3af;
}
</style>
