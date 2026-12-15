require_relative "lib/crawlora/nhl/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-nhl"
  spec.version = Crawlora::Nhl::VERSION
  spec.summary = "NHL API client for Crawlora (32 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted NHL API. Access team schedules, rosters, scores, standings, game summaries, and player statistics. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nhl-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-nhl", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-nhl/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
