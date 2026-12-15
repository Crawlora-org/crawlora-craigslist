use crawlora_craigslist::{
    Client, CraigslistCategoriesParams, ModelCraigslistCategoriesResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .craigslist
        .categories(CraigslistCategoriesParams {
            area: Some("sfbay".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelCraigslistCategoriesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
