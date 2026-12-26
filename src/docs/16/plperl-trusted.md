<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>45.5. Niveaux de confiance de PL/Perl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plperl-global.html" title="45.4. Valeurs globales dans PL/Perl" /><link rel="next" href="plperl-triggers.html" title="45.6. Triggers PL/Perl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plperl.html">PL/Perl  --  Langage de procédures Perl</a></span> » <span class="breadcrumb-node">Niveaux de confiance de PL/Perl</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plperl-global.html" title="45.4. Valeurs globales dans PL/Perl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plperl-triggers.html" title="45.6. Triggers PL/Perl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">45.4. Valeurs globales dans PL/Perl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 45.6. Triggers PL/Perl</td></tr></table></div><div class="sect1" id="PLPERL-TRUSTED"><div class="titlepage"><div><div><h2 class="title" style="clear: both">45.5. Niveaux de confiance de PL/Perl <a href="#PLPERL-TRUSTED" class="id_link">#</a></h2></div></div></div><a id="id-1.8.10.13.2" class="indexterm"></a><p>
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
</p><pre class="programlisting">CREATE FUNCTION badfunc() RETURNS integer AS $$
    my $tmpfile = "/tmp/badfile";
    open my $fh, '&gt;', $tmpfile
        or elog(ERROR, qq{could not open the file "$tmpfile": $!});
    print $fh "Testing writing to a file\n";
    close $fh or elog(ERROR, qq{could not close the file "$tmpfile": $!});
    return 1;
$$ LANGUAGE plperl;
   </pre><p>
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
   </p></div></div></div></body></html>