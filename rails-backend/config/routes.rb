Rails.application.routes.draw do
  root :to => 'home#index'
  mount ShopifyApp::Engine, at: '/'
  
  # Endpoint for the frontend to ask questions
  post '/analytics/ask', to: 'analytics#query'
end
