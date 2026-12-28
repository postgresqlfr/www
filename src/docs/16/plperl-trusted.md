---
title: "45.5. Niveaux de confiance de PL/Perl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plperl.html">PL/Perl  --  Langage de procédures Perl</a></span> » <span class="breadcrumb-node">Niveaux de confiance de PL/Perl</span><div class="supported-versions">Supported Versions: <a href="../18/plperl-trusted.html">18</a> / <a href="../17/plperl-trusted.html">17</a> / <strong>16</strong> / <a href="../15/plperl-trusted.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plperl-global.html" title="45.4. Valeurs globales dans PL/Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 45.4. Valeurs globales dans PL/Perl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/plperl-trusted.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plperl-triggers.html" title="45.6. Triggers PL/Perl">45.6. Triggers PL/Perl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 45\.5\. Niveaux de confiance de PL/Perl { id="PLPERL-TRUSTED" }

<div class="pgContent"><a id="id-1.8.10.13.2" class="indexterm"></a><p>
   Normalement, PL/Perl est installé en tant que langage de programmation de
   <span class="quote">« <span class="quote">confiance</span> »</span>, de nom <code class="literal">plperl</code>. Durant cette installation,
   certaines commandes Perl sont désactivées pour préserver la sécurité. En
   général, les commandes qui interagissent avec l'environnement sont
   restreintes. Cela inclut les commandes sur les descripteurs de fichiers,
   <code class="literal">require</code> et <code class="literal">use</code> (pour les modules
   externes). Il n'est pas possible d'accéder aux fonctions et variables
   internes du processus du serveur de base de données ou d'obtenir un accès au
   niveau du système d'exploitation avec les droits du processus serveur, tel
   qu'une fonction C peut le faire. Ainsi, n'importe quel utilisateur sans
   droits sur la base de données est autorisé à utiliser ce langage.
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Le langage PL/Perl de confiance se base sur le module
    <code class="literal">Opcode</code> de Perl pour préserver la sécurité.
    Perl
    <a class="ulink" href="https://perldoc.perl.org/Opcode#WARNING" target="_top">documente</a>
    que ce module n'est pas efficace pour le cas d'utilisation d'un
    PL/Perl de confiance. Si vos besoins en sécurité sont incompatibles
    avec l'incertitude de cet avertissement, considérez d'exécuter
    <code class="literal">REVOKE USAGE ON LANGUAGE plperl FROM PUBLIC</code>.
   </p></div><p>
   Voici l'exemple d'une fonction qui ne fonctionnera pas car les commandes système
   ne sont pas autorisées pour des raisons de sécurité :
</p></div>

```sql
CREATE FUNCTION badfunc() RETURNS integer AS $$
    my $tmpfile = "/tmp/badfile";
    open my $fh, '>', $tmpfile
        or elog(ERROR, qq{could not open the file "$tmpfile": $!});
    print $fh "Testing writing to a file\n";
    close $fh or elog(ERROR, qq{could not close the file "$tmpfile": $!});
    return 1;
$$ LANGUAGE plperl;
   
```

<div class="pgContent"><p>
   La création de cette fonction échouera car le validateur détectera
   l'utilisation par cette fonction d'une opération interdite.
  </p><p>
   Il est parfois souhaitable d'écrire des fonctions Perl qui ne sont pas
   restreintes. Par exemple, on peut souhaiter vouloir envoyer des courriers
   électroniques. Pour supporter ce cas de figure, PL/Perl peut aussi être
   installé comme un langage <span class="quote">« <span class="quote">douteux</span> »</span> (habituellement nommé
   <span class="application">PL/PerlU</span>
   <a id="id-1.8.10.13.6.3" class="indexterm"></a>).
   Dans ce cas, la totalité du langage Perl est accessible. Lors de
   l'installation du langage, le nom
   du langage <code class="literal">plperlu</code> sélectionnera la version douteuse de
   PL/Perl.
  </p><p>
   Les auteurs des fonctions <span class="application">PL/PerlU</span> doivent faire attention au
   fait que celles-ci ne puissent être utilisées pour faire quelque chose de non
   désiré car cela donnera la possibilité d'agir comme si l'on possédait les
   privilèges d'administrateur de la base de données. Il est à noter que le
   système de base de données ne permet qu'aux superutilisateurs de créer des
   fonctions dans un langage douteux.
  </p><p>
   Si la fonction ci-dessus a été créée par un superutilisateur en utilisant
   le langage <code class="literal">plperlu</code>, l'exécution de celle-ci réussira.
  </p><p>
   De la même façon, les blocs de procédure anonymes écris en perl peuvent utiliser
   les opérations restreintes si le langage est spécifié comme
   <code class="literal">plperlu</code> plutôt que <code class="literal">plperl</code>, mais l'appelant
   doit être un superutilisateur.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Bien que les fonctions <span class="application">PL/Perl</span> s'exécutent dans un
    interpréteur Perl séparé pour chaque rôle SQL, toutes les fonctions
    <span class="application">PL/PerlU</span> exécutées dans la même session utilisent
    un seul interpréteur Perl (qui n'est pas un de ceux utilisés par les fonctions
    <span class="application">PL/Perl</span>). Ceci permet aux fonctions
    <span class="application">PL/PerlU</span> de partager librement des données, mais
    aucune communication ne peut survenir entre des fonctions
    <span class="application">PL/Perl</span> et <span class="application">PL/PerlU</span>.
   </p></div><div class="note"><h3 class="title">Note</h3><p>
    Perl ne peut pas supporter plusieurs interpréteurs à l'intérieur d'un seul
    processus sauf s'il a été construit avec les bonnes options, soit
    <code class="literal">usemultiplicity</code> soit <code class="literal">useithreads</code>.
    (<code class="literal">usemultiplicity</code> est préféré sauf si vous avez besoin
    d'utiliser des threads. Pour plus de détails, voir la page de manuel de
    <span class="citerefentry"><span class="refentrytitle">perlembed</span></span>.) Si
    <span class="application">PL/Perl</span> est utilisé avec une copie de Perl qui
    n'a pas été construite de cette façon, alors seul un interpréteur Perl par
    session sera disponible, et donc une session ne pourra exécuter soit que
    des fonctions <span class="application">PL/PerlU</span>, soit que des fonctions
    <span class="application">PL/Perl</span> qui sont appelées par le même rôle SQL.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plperl-global.html" title="45.4. Valeurs globales dans PL/Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 45.4. Valeurs globales dans PL/Perl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/plperl-trusted.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plperl-triggers.html" title="45.6. Triggers PL/Perl">45.6. Triggers PL/Perl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/plperl-trusted.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plperl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
