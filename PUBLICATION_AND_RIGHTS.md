# Public release, attribution, and rights checklist

**Read this before making the repository public.** This is practical information, not legal advice.

## 1. Public GitHub release is not a secrecy measure

A public repository makes its contents visible and permits GitHub users to view and fork it under GitHub's terms. Public posting can create a dated, discoverable record of the material, but it does not stop someone from independently implementing a similar idea or using a method that is not protected by an applicable intellectual-property right.

Copyright generally protects the original expression (for example, this manuscript's wording and the source code), not the underlying idea, procedure, method, or mathematical concept. See the World Intellectual Property Organization's copyright guidance:

- https://www.wipo.int/en/web/copyright/protection

## 2. If patent or commercial protection matters, pause before public disclosure

If the intended long-term protection includes a patent or a commercial invention right, do not assume that uploading to GitHub secures it. Public disclosure before filing can affect patent novelty in many jurisdictions. WIPO advises filing before public disclosure; national grace periods differ. Turkey has a statutory 12-month provision for certain non-prejudicial disclosures under Industrial Property Code Article 84, but this should not be assumed to preserve rights abroad or cover every disclosure. Obtain advice from a Turkish patent attorney / patent and trademark agent before publishing enabling technical details if patentability is a serious goal.

Useful starting points:

- WIPO patent FAQ: https://www.wipo.int/en/web/patents/faq_patents
- WIPO patent protection guidance: https://www.wipo.int/en/web/patents/protection
- TÜRKPATENT material discussing Article 84: https://webim.turkpatent.gov.tr/file/952889da-ef08-4569-b18d-4975390fd189?download=

## 3. No open-source license is included intentionally

This release does not include an MIT, Apache-2.0, GPL, or Creative Commons license. The intent is not to grant broad permission to reuse or modify the code or manuscript by default. Under GitHub's documentation, absent a license, default copyright rules apply; however, public GitHub repositories are still visible and may be forked under GitHub's terms. Therefore, “no license” is not confidentiality and is not a guarantee against copying.

GitHub documentation:

- https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository
- https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility

If you later choose to allow reuse, select a license deliberately. Software and manuscript/data licensing may need different terms.

## 4. Create a stronger provenance record

Before release:

1. Replace all author placeholders in the manuscript and README.
2. Keep the original source files, experiment output, and this checksum manifest.
3. Commit the release from your own GitHub account. Consider signing commits/tags with a key you control; GitHub records persistent verification metadata for verified signed commits.
4. Create a version tag such as `v0.1.0` and a GitHub Release.
5. Consider connecting the repository to Zenodo and archiving that release to obtain a DOI. Zenodo imports new releases after the repository is connected.
6. Keep independent dated copies of the files and your research notes.

Official documentation:

- GitHub signed commit verification: https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification
- Zenodo GitHub integration: https://help.zenodo.org/docs/github/enable-repository/
- GitHub citation files: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files

A GitHub commit, signed commit, tag, or Zenodo DOI can help establish a provenance trail for a particular version. None of these independently proves that a general idea or method legally belongs exclusively to one person.

## 5. Before clicking “Publish repository”

- [ ] I have decided whether I am willing to publicly disclose the described method.
- [ ] I have considered patent advice before disclosure if patent protection may matter.
- [ ] I replaced `[REPLACE ...]` and `[COMPLETE]` placeholders.
- [ ] I checked that the author name is correct and reflects actual authorship.
- [ ] I reviewed all reported values against the console output.
- [ ] I have not included private keys, passwords, tokens, personal data, or confidential project files.
- [ ] I intentionally decided whether to include a license. This package includes none by default.

## 6. What this release can and cannot establish

It can document the exact manuscript, code, configuration, and output that were publicly released at a particular point in time. It cannot guarantee exclusive ownership of the underlying mathematical idea, establish patentability, replace a patent application, or prove that no earlier similar work exists.
