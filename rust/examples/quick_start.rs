use crawlora_nhl::{Client, ModelNhlObjectResponseDoc, NhlClubScheduleParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .nhl
        .club_schedule(NhlClubScheduleParams {
            team: Some("TOR".to_owned()),
            season: Some("20252026".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelNhlObjectResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
