<template>
  <div class="about-page">
    <h1 class="page-title">About TicketStore</h1>

    <div class="content-card">
      <p class="intro-text">
        Welcome to TicketStore, your premier destination for discovering and
        purchasing tickets to the world's most exciting events. Since our
        inception, we've been committed to making event experiences accessible
        to everyone.
      </p>

      <h2 class="section-title">Our Mission</h2>
      <p class="section-text">
        We strive to connect people with unforgettable experiences by providing
        a seamless, secure, and user-friendly platform for ticket purchases.
        Whether it's concerts, sports events, theater performances, or
        conferences, we've got you covered.
      </p>

      <h2 class="section-title">Why Choose Us?</h2>
      <div class="features-grid">
        <div class="feature-card">
          <div class="feature-icon">✓</div>
          <div class="feature-content">
            <h3 class="feature-title">Secure Payments</h3>
            <p class="feature-desc">
              Your transactions are protected with industry-leading security
            </p>
          </div>
        </div>
        <div class="feature-card">
          <div class="feature-icon">⚡</div>
          <div class="feature-content">
            <h3 class="feature-title">Instant Delivery</h3>
            <p class="feature-desc">
              Get your tickets delivered immediately after purchase
            </p>
          </div>
        </div>
        <div class="feature-card">
          <div class="feature-icon">🎫</div>
          <div class="feature-content">
            <h3 class="feature-title">Wide Selection</h3>
            <p class="feature-desc">Access to thousands of events worldwide</p>
          </div>
        </div>
        <div class="feature-card">
          <div class="feature-icon">💬</div>
          <div class="feature-content">
            <h3 class="feature-title">24/7 Support</h3>
            <p class="feature-desc">
              Our customer service team is always here to help
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.about-page {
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
.content-card {
  background-color: white;
  border-radius: 1rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  padding: 2rem;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}
.intro-text {
  font-size: 1.125rem;
  color: #374151;
  line-height: 1.7;
}
.section-title {
  font-size: 1.5rem;
  font-weight: bold;
  color: #111827;
}
.section-text {
  color: #374151;
  line-height: 1.7;
}
.features-grid {
  display: grid;
  grid-template-columns: repeat(1, 1fr);
  gap: 1.5rem;
}
@media (min-width: 768px) {
  .features-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
.feature-card {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
}
.feature-icon {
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
.feature-content {
  display: flex;
  flex-direction: column;
}
.feature-title {
  font-weight: 600;
  color: #111827;
  margin-bottom: 0.25rem;
}
.feature-desc {
  color: #4b5563;
  font-size: 0.875rem;
}
</style>
