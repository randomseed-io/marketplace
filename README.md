# randomseed plugin marketplace

Plugins shared by random:seed.

| Plugin | Version | Licence |
| --- | --- | --- |
| [apophatic-enactivist](https://randomseed.io/software/apophatic-enactivist/) | 0.1.6 | CC-BY-4.0 |
| [web-archive-fetch](https://randomseed.io/software/web-archive-fetch/) | 0.3.0 | MIT |

Register this marketplace once per client. Run the install command for each plugin you want.
For a local copy, unpack the marketplace ZIP and replace the GitHub repository name
in the first command with the absolute path to the unpacked folder.

## Claude Code

```sh
claude plugin marketplace add randomseed-io/marketplace
claude plugin install apophatic-enactivist@randomseed
claude plugin install web-archive-fetch@randomseed
```

To refresh the Git marketplace and update installed plugins,
run the relevant commands below.

```sh
claude plugin marketplace update randomseed
claude plugin update apophatic-enactivist@randomseed
claude plugin update web-archive-fetch@randomseed
```

## Codex

```sh
codex plugin marketplace add randomseed-io/marketplace
codex plugin add apophatic-enactivist@randomseed
codex plugin add web-archive-fetch@randomseed
```

To refresh the Git marketplace and update installed plugins,
run the relevant commands below.

```sh
codex plugin marketplace upgrade randomseed
codex plugin add apophatic-enactivist@randomseed
codex plugin add web-archive-fetch@randomseed
```

Each plugin includes its own LICENSE. This tree is generated from the plugin
repositories. Make changes upstream and regenerate the marketplace.
