class AnalyticsController < AuthenticatedController
  # This controller is protected by Shopify App Authentication
  # It expects the user to be logged in to a Shopify Store.

  def query
    # 1. Get the question from the frontend (React/embedded app)
    question = params[:question]
    
    # 2. Get current shop details from session
    current_shop = ShopifyAPI::Shop.current
    shop_domain = current_shop.domain
    # In a real app, retrieve the Offline/Online Token securely from DB
    access_token = current_shopify_session.token 

    # 3. Call the Python AI Service
    response = HTTParty.post(
      "http://localhost:8000/ask",
      body: {
        shop_domain: shop_domain,
        access_token: access_token, 
        query: question
      }.to_json,
      headers: { 'Content-Type' => 'application/json' }
    )

    if response.success?
      render json: { answer: response.parsed_response['answer'] }
    else
      render json: { error: "AI Service failed" }, status: 500
    end
  end
end
