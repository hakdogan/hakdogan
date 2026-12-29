# Software craftsman, in Java since 2005

**Maintainer of authzen-enforcer · JUG İstanbul co-leader · Speaker and author**

**Read:** [Medium](https://hakdogan.medium.com/) ·
[Foojay](https://foojay.io/today/author/huseyin-akdogan/) ·
[DZone](https://dzone.com/authors/hakdogan)

**Follow:** <a href="https://www.linkedin.com/in/hakdogan"><img src="assets/linkedin.svg" width="14" height="14" alt=""> LinkedIn</a> &nbsp;&nbsp;
<a href="https://x.com/hakdoganhoca"><img src="assets/x.svg" width="14" height="14" alt=""> X (Twitter)</a> &nbsp;&nbsp;
<a href="https://bsky.app/profile/hakdogan.bsky.social"><img src="assets/bluesky.svg" width="14" height="14" alt=""> Bluesky</a> &nbsp;&nbsp;
<a href="https://foojay.social/@hakdogan"><img src="assets/mastodon.svg" width="14" height="14" alt=""> Mastodon</a> &nbsp;&nbsp;
<a href="https://www.youtube.com/@AkdoganHuseyin"><img src="assets/youtube.svg" width="14" height="14" alt=""> YouTube</a>

I'm Hüseyin, a backend engineer based in İstanbul. I have spent most of my career building enterprise systems, and these days I work mostly on authorization: I maintain an open source Policy Enforcement Point for the [OpenID AuthZEN Authorization API](https://openid.net/specs/authorization-api-1_0-final.html) and contribute to Keycloak. I also write and speak about the Java platform, and I'm a [DZone Core member and Java expert](https://dzone.com/authors/hakdogan) and the author of [*Elasticsearch Indexing*](https://www.packtpub.com/en-us/product/elasticsearch-indexing-9781783987023) (Packt, 2015).

## Maintaining

| Project | What it is |
| --- | --- |
| [authzen-enforcer](https://github.com/authzenenforcer/authzen-enforcer) | AuthZEN Policy Enforcement Point for Java: a zero-dependency client and a Spring Boot 4 starter, fail-closed by default |
| [quarkus-authzen-enforcer](https://github.com/quarkiverse/quarkus-authzen-enforcer) | The Quarkus extension, developed in the Quarkiverse ([docs](https://docs.quarkiverse.io/quarkus-authzen-enforcer/dev/)) |
| [authzen-enforcer-examples](https://github.com/authzenenforcer/authzen-enforcer-examples) | Runnable examples for plain Java, Spring MVC, Spring WebFlux and Quarkus, with Keycloak or Cerbos as the decision point |

## Contributing

- **[Keycloak](https://github.com/keycloak/keycloak/pulls?q=is%3Apr+author%3Ahakdogan)**: [removed an N+1 query from composite role expansion](https://github.com/keycloak/keycloak/pull/50370) and [added validation of the scopes in scope permissions](https://github.com/keycloak/keycloak/pull/50181)
- **[Spring Security](https://github.com/spring-projects/spring-security/pulls?q=is%3Apr+author%3Ahakdogan)**: [preserved the DPoP token type of persisted authorized clients](https://github.com/spring-projects/spring-security/pull/20216)
- **[Janssen Project](https://github.com/JanssenProject/jans/pulls?q=is%3Apr+author%3Ahakdogan)**: [kept the AuthZEN short-circuit reason out of shared responses](https://github.com/JanssenProject/jans/pull/15976)

## Writing

- [A2A in Action: Agents from Three Teams Vet One Dependency](https://hakdogan.medium.com/a2a-in-action-agents-from-three-teams-vet-one-dependency-7dccdce73484) · Dec 2026 · [code](https://github.com/hakdogan/a2a-in-action)
- [An Introduction to OpenID AuthZEN and authzen-enforcer, a Java SDK](https://hakdogan.medium.com/an-introduction-to-openid-authzen-and-authzen-enforcer-a-java-sdk-933f2122bdd9) · Nov 2026
- [Introduction to Error Prone: How to Catch Bugs at Compile Time](https://hakdogan.medium.com/introduction-to-error-prone-how-to-catch-bugs-at-compile-time-03d1396be267) · Oct 2026 · [code](https://github.com/hakdogan/error-prone-in-action)
- [HTTP QUERY Method Explained: RFC 10008, Ecosystem Adoption, and a Quarkus Implementation](https://hakdogan.medium.com/http-query-method-explained-rfc-10008-ecosystem-adoption-and-a-quarkus-implementation-15192b23c53d) · Jul 2026 · [code](https://github.com/hakdogan/http-query-method)
- [DPoP: What It Is, How It Works, and Why Bearer Tokens Aren't Enough](https://hakdogan.medium.com/dpop-what-it-is-how-it-works-and-why-bearer-tokens-arent-enough-d37bcbbe4493) · Mar 2026 · [code](https://github.com/hakdogan/quarkus-dpop-example)

<details>
<summary><b>Earlier articles</b></summary>

- [Introduction to intermediate operations modeler: Stream Gatherers](https://hakdogan.medium.com/introduction-to-intermediate-operations-modeler-stream-gatherers-c9d701b9403f) · Mar 2025
- [The Basis of Virtual Threads: Continuations](https://hakdogan.medium.com/the-basis-of-virtual-threads-continuations-e54c9d2aec8) · Apr 2023
- [An introduction to Scoped Values in Java](https://hakdogan.medium.com/an-introduction-to-scoped-values-in-java-7b63ff4364a6) · Feb 2023
- [How to Serve Azure Storage Resources with Grant Limited Access using SAS?](https://hakdogan.medium.com/how-to-serve-azure-storage-resources-with-grant-limited-access-using-sas-a0dde4fc36bd) · Jul 2021
- [How to Keep Elasticsearch in Sync with Relational Databases?](https://hakdogan.medium.com/how-to-keep-elasticsearch-in-sync-with-relational-databases-a8c4c2b4c9fe) · Dec 2020

</details>

## Speaking

- **Apr 2026** · [Beyond the Gateway: Fine-Grained Authorization for AI Agents](https://www.javaday.istanbul/copy-of-home?pgid=mqry85np1-73cf6999-8869-4f14-8553-0329f2050397) · Java Day İstanbul
- **Aug 2023** · [Project Loom: Virtual Threads](https://www.youtube.com/watch?v=rw1wdPDH7LY) · FolksDev & Türkiye Java Community
- **Jul 2021** · [JWT RBAC with Quarkus](https://www.youtube.com/watch?v=Mo6jHsThuYg) · JUG İstanbul

<details>
<summary><b>Earlier talks</b></summary>

- **Jan 2021** · Reactive Programming: origins, trade-offs and adoption · Agile Software Development Turkey
- **Nov 2020** · [Introduction to Quarkus](https://www.youtube.com/watch?v=aFwA1QdgBAI) · JUG İstanbul
- **Oct 2020** · [CI/CD with Azure DevOps](https://www.youtube.com/watch?v=9IQX114UQrY) · JUG İstanbul
- **Aug 2020** · [Introduction to Apache Kafka](https://www.youtube.com/watch?v=6HJTluk9-xw) · JUG İstanbul
- **Apr 2020** · Java 9 to 14 (four-part series) · JUG İstanbul
- **Feb 2020** · Applying RxJava to Legacy Code · JUG İstanbul
- **Feb 2019** · Load Testing and Integration with JUnit · JUG İstanbul
- **Oct 2018** · Eclipse Vert.x · JUG İstanbul
- **Aug 2017** · Java Platform Module System (JPMS) · JUG İstanbul

</details>

## Community

- **[JUG İstanbul](https://www.jugistanbul.org/)**: co-leader, organizer and speaker
- **[Java Day İstanbul](https://www.javaday.istanbul/)**: technical and organizing committees, 2015–2022
- **[JakartaOne Livestream Turkish](https://jakartaone.org/2021/turkish/)**: program committee, 2021
