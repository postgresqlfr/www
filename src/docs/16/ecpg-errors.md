---
title: "36.8. Gestion des Erreurs"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Gestion des Erreurs</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-errors.html">18</a> / <a href="../17/ecpg-errors.html">17</a> / <strong>16</strong> / <a href="../15/ecpg-errors.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ecpg-descriptors.html" title="36.7. Utiliser les Zones de Descripteur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.7. Utiliser les Zones de Descripteur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/ecpg-errors.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ecpg-preproc.html" title="36.9. Directives de Préprocesseur">36.9. Directives de Préprocesseur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 36\.8\. Gestion des Erreurs { id="ECPG-ERRORS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ecpg-errors.html#ECPG-WHENEVER">36.8.1. Mettre en Place des Callbacks</a></span></dt><dt><span class="sect2"><a href="ecpg-errors.html#ECPG-SQLCA">36.8.2. sqlca</a></span></dt><dt><span class="sect2"><a href="ecpg-errors.html#ECPG-SQLSTATE-SQLCODE">36.8.3. <code class="literal">SQLSTATE</code> contre <code class="literal">SQLCODE</code></a></span></dt></dl></div><p>
   Cett section explique comment vous pouvez traiter des conditions
   d'exception et des avertissements dans un programme SQL embarqué.
   Il y a deux fonctionnalités non-exclusives pour cela.

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem">
      Des fonctions de rappel (callbacks) peuvent être configurées
      pour traiter les conditions d'avertissement et d'erreur en
      utilisant la commande <code class="literal">WHENEVER</code>.
     </li><li class="listitem">
      Des informations détaillées à propos de l'erreur ou de l'avertissement
      peuvent être obtenues de la variable <code class="varname">sqlca</code>.
     </li></ul></div><p>
  </p></div>

### 36\.8\.1\. Mettre en Place des Callbacks { id="ECPG-WHENEVER" }

<div class="pgContent"><p>
    Une méthode simple pour intercepter des erreurs et des avertissements
    est de paramétrer des actions spécifiques à exécuter dès qu'une condition
    particulière se produit. En général :
    </p><pre class="programlisting">
EXEC SQL WHENEVER <em class="replaceable"><code>condition</code></em> <em class="replaceable"><code>action</code></em>;
    </pre><p>
   </p><p>
    <em class="replaceable"><code>condition</code></em> peut être un des éléments suivants :

    </p><div class="variablelist"><dl class="variablelist"><dt id="ECPG-WHENEVER-SQLERROR"><span class="term"><code class="literal">SQLERROR</code></span> <a href="#ECPG-WHENEVER-SQLERROR" class="id_link">#</a></dt><dd><p>
        L'action spécifiée est appelée dès qu'une erreur se produit durant
        l'exécution d'un ordre SQL.
       </p></dd><dt id="ECPG-WHENEVER-SQLWARNING"><span class="term"><code class="literal">SQLWARNING</code></span> <a href="#ECPG-WHENEVER-SQLWARNING" class="id_link">#</a></dt><dd><p>
        L'action spécifiée est appelée dès qu'un avertissement se produit
        durant l'exécution d'un ordre SQL.
       </p></dd><dt id="ECPG-WHENEVER-NOT-FOUND"><span class="term"><code class="literal">NOT FOUND</code></span> <a href="#ECPG-WHENEVER-NOT-FOUND" class="id_link">#</a></dt><dd><p>
        L'action spécifiée est appelée dès qu'un ordre SQL
        récupère ou affecte zéro enregistrement. (Cette condition n'est
        pas une erreur, mais vous pourriez être intéressé par un traitement
        spécial dans ce cas).
       </p></dd></dl></div><p>
   </p><p>
    <em class="replaceable"><code>action</code></em> peut être un des éléments suivants:

    </p><div class="variablelist"><dl class="variablelist"><dt id="ECPG-WHENEVER-CONTINUE"><span class="term"><code class="literal">CONTINUE</code></span> <a href="#ECPG-WHENEVER-CONTINUE" class="id_link">#</a></dt><dd><p>
        Cela signifie en fait que la condition est ignorée. C'est le
        comportement par défaut.
       </p></dd><dt id="ECPG-WHENEVER-GOTO"><span class="term"><code class="literal">GOTO <em class="replaceable"><code>label</code></em></code><br /></span><span class="term"><code class="literal">GO TO <em class="replaceable"><code>label</code></em></code></span> <a href="#ECPG-WHENEVER-GOTO" class="id_link">#</a></dt><dd><p>
        Sauter au label spécifié (en utilisant un ordre <code class="literal">goto</code>
        C).
       </p></dd><dt id="ECPG-WHENEVER-SQLPRINT"><span class="term"><code class="literal">SQLPRINT</code></span> <a href="#ECPG-WHENEVER-SQLPRINT" class="id_link">#</a></dt><dd><p>
        Affiche un message vers la sortie standard. C'est utile pour
        des programmes simples ou durant le prototypage. Le détail du
        message ne peut pas être configuré.
       </p></dd><dt id="ECPG-WHENEVER-STOP"><span class="term"><code class="literal">STOP</code></span> <a href="#ECPG-WHENEVER-STOP" class="id_link">#</a></dt><dd><p>
        Appelle <code class="literal">exit(1)</code>, ce qui mettra fin au
        programme.
       </p></dd><dt id="ECPG-WHENEVER-DO-BREAK"><span class="term"><code class="literal">DO BREAK</code></span> <a href="#ECPG-WHENEVER-DO-BREAK" class="id_link">#</a></dt><dd><p>
        Exécuter l'ordre C <code class="literal">break</code>. Cela ne devrait
        être utilisé que dans des boucles ou des ordres <code class="literal">switch</code>.
       </p></dd><dt id="ECPG-WHENEVER-DO-CONTINUE"><span class="term"><code class="literal">DO CONTINUE</code></span> <a href="#ECPG-WHENEVER-DO-CONTINUE" class="id_link">#</a></dt><dd><p>
        Exécute l'instruction C <code class="literal">continue</code>. Ceci doit
        seulement être utilisé dans les instructions de boucle. Son exécution
        fait que le flot de contrôle est renvoyé au sommet de la boucle.
       </p></dd><dt id="ECPG-WHENEVER-CALL"><span class="term"><code class="literal">CALL <em class="replaceable"><code>name</code></em> (<em class="replaceable"><code>args</code></em>)</code><br /></span><span class="term"><code class="literal">DO <em class="replaceable"><code>name</code></em> (<em class="replaceable"><code>args</code></em>)</code></span> <a href="#ECPG-WHENEVER-CALL" class="id_link">#</a></dt><dd><p>
        Appelle la fonction C spécifiée avec les arguments spécifiés. (Son
        utilisation est différente des instructions <code class="literal">CALL</code> et
        <code class="literal">DO</code> dans la grammaire habituelle de PostgreSQL.)
       </p></dd></dl></div><p>

    Le standard SQL ne fournit que les actions
    <code class="literal">CONTINUE</code> et <code class="literal">GOTO</code> (and
    <code class="literal">GO TO</code>).
   </p><p>
    Voici un exemple de ce que pourriez vouloir utiliser dans un programme
    simple. Il affichera un message quand un avertissement se produit et
    tuera le programme quand une erreur se produit:
    </p><pre class="programlisting">
EXEC SQL WHENEVER SQLWARNING SQLPRINT;
EXEC SQL WHENEVER SQLERROR STOP;
    </pre><p>
   </p><p>
    L'ordre <code class="literal">EXEC SQL WHENEVER</code> est une directive
    du préprocesseur SQL, pas un ordre SQL. L'action sur erreur ou
    avertissement qu'il met en place s'applique à tous les ordres SQL
    embarqués qui apparaissent après le point où le gestionnaire est
    mis en place, sauf si une autre action a été mise en place pour la
    même condition entre le premier <code class="literal">EXEC SQL WHENEVER</code>
    et l'ordre SQL entrainant la condition, quel que soit le déroulement
    du programme C. Par conséquent, aucun des extraits des deux
    programmes C suivants n'aura l'effet escompté :
    </p></div>

```sql
/*
 * WRONG
 */
int main(int argc, char *argv[])
{
    ...
    if (verbose) {
        EXEC SQL WHENEVER SQLWARNING SQLPRINT;
    }
    ...
    EXEC SQL SELECT ...;
    ...
}
    
```

<div class="pgContent"><p>

    </p></div>

```sql
/*
 * WRONG
 */
int main(int argc, char *argv[])
{
    ...
    set_error_handler();
    ...
    EXEC SQL SELECT ...;
    ...
}

static void set_error_handler(void)
{
    EXEC SQL WHENEVER SQLERROR STOP;
}
    
```

<div class="pgContent"><p>
   </p></div>

### 36\.8\.2\. sqlca { id="ECPG-SQLCA" }

<div class="pgContent"><p>
    Pour une gestion plus approfondie des erreurs, l'interface SQL
    embarquée fournit une variable globale appelée <code class="varname">sqlca</code>
    (SQL communication area, ou zone de communication SQL)
    qui a la structure suivante :
    </p><pre class="programlisting">
struct
{
    char sqlcaid[8];
    long sqlabc;
    long sqlcode;
    struct
    {
        int sqlerrml;
        char sqlerrmc[SQLERRMC_LEN];
    } sqlerrm;
    char sqlerrp[8];
    long sqlerrd[6];
    char sqlwarn[8];
    char sqlstate[5];
} sqlca;
    </pre><p>
    (Dans un programme multi-threadé, chaque thread récupère automatiquement
    sa propre copie de <code class="varname">sqlca</code>. Ce fonctionnement est similaire
    à celui de la variable C globale <code class="varname">errno</code>.)
    <code class="varname">errno</code>.)
   </p><p>
    <code class="varname">sqlca</code> couvre à la fois les avertissements
    et les erreurs. Si plusieurs avertissements ou erreurs se produisent
    durant l'exécution d'un ordre, alors <code class="varname">sqlca</code>
    ne contiendra d'informations que sur le dernier.
   </p><p>
    Si aucune erreur ne s'est produite durant le dernier ordre
    <acronym class="acronym">SQL</acronym>,
    <code class="literal">sqlca.sqlcode</code> vaudra 0
    <code class="literal">sqlca.sqlstate</code> vaudra
    <code class="literal">"00000"</code>.  Si un avertissement ou erreur s'est produit, alors
    <code class="literal">sqlca.sqlcode</code> sera négatif
    <code class="literal">sqlca.sqlstate</code> sera différent de
    <code class="literal">"00000"</code>.  Une valeur positive de
    <code class="literal">sqlca.sqlcode</code> indique une condition sans gravité
    comme le fait que la dernière requête ait retourné zéro enregistrements.
    <code class="literal">sqlcode</code> et <code class="literal">sqlstate</code> sont deux
    différents schémas de code d'erreur ; les détails sont fournis plus bas.
   </p><p>
    Si le dernier ordre SQL a réussi, alors
    <code class="literal">sqlca.sqlerrd[1]</code> contient l'OID de la ligne traitée,
    si applicable, et
    <code class="literal">sqlca.sqlerrd[2]</code> contient le nombre d'enregistrements
    traités ou retournés, si applicable à la commande.
   </p><p>
    En cas d'erreur ou d'avertissement,
    <code class="literal">sqlca.sqlerrm.sqlerrmc</code> contiendra une chaine
    qui décrira une erreur. Le champ
    <code class="literal">sqlca.sqlerrm.sqlerrml</code> contiendra la longueur
    du message d'erreur qui est stocké dans
    <code class="literal">sqlca.sqlerrm.sqlerrmc</code> (le résultat de
    <code class="function">strlen()</code>, par réellement intéressant pour
    un programmeur C). Notez que certains messages sont trop longs pour
    tenir dans le tableau de taille fixe <code class="literal">sqlerrmc</code>;
    ils seront tronqués.
   </p><p>
    En cas d'avertissement, <code class="literal">sqlca.sqlwarn[2]</code> est positionné
    à <code class="literal">W</code>. (Dans tous les autres cas, il est positionné
    à quelque chose de différent de <code class="literal">W</code>.) Si
    <code class="literal">sqlca.sqlwarn[1]</code> est positionné à
    <code class="literal">W</code>, alors une valeur a été tronquée quand elle a été
    stockée dans une variable hôte. <code class="literal">sqlca.sqlwarn[0]</code> est
    positionné à <code class="literal">W</code> si n'importe lequel des autres éléments
    est positionné pour indiquer un avertissement.
   </p><p>
    Les champs <code class="structfield">sqlcaid</code>,
    <code class="structfield">sqlabc</code>,
    <code class="structfield">sqlerrp</code>, et les éléments restants de
    <code class="structfield">sqlerrd</code> et
    <code class="structfield">sqlwarn</code> ne contiennent pour le moment
    aucune information utile.
   </p><p>
    La structure <code class="varname">sqlca</code> n'est pas définie dans le
    standard SQL, mais est implémentée dans plusieurs autres systèmes
    de base de données. Les définitions sont similaires dans leur
    principe, mais si vous voulez écrire des applications portables,
    vous devriez étudier les différentes implémentations de façon
    attentive.
   </p><p>
    Voici un exemple qui combine l'utilisation de <code class="literal">WHENEVER</code>
    et de <code class="varname">sqlca</code>, en affichant le contenu de
    <code class="varname">sqlca</code> quand une erreur se produit. Cela pourrait être
    utile pour déboguer ou prototyper des applications, avant d'installer
    un gestionnaire d'erreurs plus <span class="quote">« <span class="quote">user-friendly</span> »</span>.

    </p><pre class="programlisting">
EXEC SQL WHENEVER SQLERROR CALL print_sqlca();

void
print_sqlca()
{
    fprintf(stderr, "==== sqlca ====\n");
    fprintf(stderr, "sqlcode: %ld\n", sqlca.sqlcode);
    fprintf(stderr, "sqlerrm.sqlerrml: %d\n", sqlca.sqlerrm.sqlerrml);
    fprintf(stderr, "sqlerrm.sqlerrmc: %s\n", sqlca.sqlerrm.sqlerrmc);
    fprintf(stderr, "sqlerrd: %ld %ld %ld %ld %ld %ld\n", sqlca.sqlerrd[0],sqlca.sqlerrd[1],sqlca.sqlerrd[2],
                                                          sqlca.sqlerrd[3],sqlca.sqlerrd[4],sqlca.sqlerrd[5]);
    fprintf(stderr, "sqlwarn: %d %d %d %d %d %d %d %d\n", sqlca.sqlwarn[0], sqlca.sqlwarn[1], sqlca.sqlwarn[2],
                                                          sqlca.sqlwarn[3], sqlca.sqlwarn[4], sqlca.sqlwarn[5],
                                                          sqlca.sqlwarn[6], sqlca.sqlwarn[7]);
    fprintf(stderr, "sqlstate: %5s\n", sqlca.sqlstate);
    fprintf(stderr, "===============\n");
}
    </pre><p>

    Le résultat pourrait ressembler à ce qui suit (ici une erreur
    due à un nom de table mal saisi) :

    </p><pre class="screen">
==== sqlca ====
sqlcode: -400
sqlerrm.sqlerrml: 49
sqlerrm.sqlerrmc: relation "pg_databasep" does not exist on line 38
sqlerrd: 0 0 0 0 0 0
sqlwarn: 0 0 0 0 0 0 0 0
sqlstate: 42P01
===============
    </pre><p>
   </p></div>

### 36\.8\.3\. <code class="literal">SQLSTATE</code> contre <code class="literal">SQLCODE</code> { id="ECPG-SQLSTATE-SQLCODE" }

<div class="pgContent"><p>
    Les champs <code class="literal">sqlca.sqlstate</code> et
    <code class="literal">sqlca.sqlcode</code> sont deux schémas qui fournissent
    des codes d'erreurs. Les deux sont dérivés du standard SQL, mais
    <code class="literal">SQLCODE</code> a été marqué comme déprécié dans l'édition
    SQL-92 du standard, et a été supprimé des éditions suivantes.
    Par conséquent, les nouvelles applications ont fortement intérêt
    à utiliser <code class="literal">SQLSTATE</code>.
   </p><p>
    <code class="literal">SQLSTATE</code> est un tableau de cinq caractères.
    Les cinq caractères contiennent des chiffres ou des lettres en
    majuscule qui représentent les codes des différentes conditions
    d'erreur et d'avertissement.
    <code class="literal">SQLSTATE</code> a un schéma hiérarchique: les deux premiers
    caractères indiquent la classe générique de la condition, les trois
    caractères suivants indiquent la sous-classe de la condition générique.
    Un état de succès est indiqué par le code <code class="literal">00000</code>.
    Les codes <code class="literal">SQLSTATE</code> sont pour la plupart définis
    dans le standard SQL. Le serveur <span class="productname">PostgreSQL</span>
    supporte nativement les codes d'erreur <code class="literal">SQLSTATE</code>;
    par conséquent, un haut niveau de cohérence entre toutes les applications
    peut être obtenu en utilisant ce schéma de codes d'erreur.
    Pour plus d'informations voyez <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>.
   </p><p>
    <code class="literal">SQLCODE</code>, le schéma d'erreurs déprécié, est un
    entier simple. Une valeur de 0 indique le succès, une valeur
    positive indique un succès avec des informations supplémentaires,
    une valeur négative indique une erreur. Le standard SQL ne définit
    que la valeur positive +100, qui indique que l'ordre précédent a
    retourné ou affecté zéro enregistrement, et aucune valeur négative
    spécifique. par conséquent, ce schéma ne fournit qu'une piètre
    portabilité et n'a pas de hiérarchie de code d'erreurs. Historiquement,
    le processeur de SQL embarqué de <span class="productname">PostgreSQL</span>
    a assigné des valeurs spécifiques de <code class="literal">SQLCODE</code> pour
    son utilisation propre, qui sont listées ci-dessous avec leur valeur
    numérique et leur nom symbolique. Rappelez vous qu'ils ne sont pas
    portables vers d'autres implémentations SQL.
    Pour simplifier le portage des applications vers le schéma
    <code class="literal">SQLSTATE</code>, les valeurs <code class="literal">SQLSTATE</code>
    sont aussi listées. Il n'y a pas, toutefois, de correspondance un à un
    ou un à plusieurs entre les deux schémas (c'est en fait du plusieurs
    à plusieurs), vous devriez donc consulter la liste globale
    <code class="literal">SQLSTATE</code> dans <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>
    au cas par cas.
   </p><p>
    Voici les valeurs de <code class="literal">SQLCODE</code> assignées :

    </p><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-NO-ERROR"><span class="term">0 (<code class="symbol">ECPG_NO_ERROR</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-NO-ERROR" class="id_link">#</a></dt><dd><p>
        Indique pas d'erreur. (SQLSTATE 00000)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-NOT-FOUND"><span class="term">100 (<code class="symbol">ECPG_NOT_FOUND</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-NOT-FOUND" class="id_link">#</a></dt><dd><p>
        C'est un état sans danger indiquant que la dernière commande
        a récupéré ou traité zéro enregistrements, ou que vous êtes
        au bout du curseur.  (SQLSTATE 02000)
       </p><p>
        Quand vous bouclez sur un curseur, vous pourriez utiliser ce code
        comme façon de détecter quand arrêter la boucle, comme ceci:
        </p><pre class="programlisting">
while (1)
{
    EXEC SQL FETCH ... ;
    if (sqlca.sqlcode == ECPG_NOT_FOUND)
        break;
}
        </pre><p>
        Mais <code class="literal">WHENEVER NOT FOUND DO BREAK</code> fait en
        fait cela en interne, il n'y a donc habituellement aucun avantage
        à écrire ceci de façon explicite.
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-OUT-OF-MEMORY"><span class="term">-12 (<code class="symbol">ECPG_OUT_OF_MEMORY</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-OUT-OF-MEMORY" class="id_link">#</a></dt><dd><p>
        Indique que votre mémoire virtuelle est épuisée. La valeur
        numérique est définie comme <code class="literal">-ENOMEM</code>.
        (SQLSTATE YE001)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-UNSUPPORTED"><span class="term">-200 (<code class="symbol">ECPG_UNSUPPORTED</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-UNSUPPORTED" class="id_link">#</a></dt><dd><p>
        Indique que le préprocesseur a généré quelque chose que la
        librairie ne connait pas. Peut-être êtes vous en train
        d'utiliser des versions incompatibles du préprocesseur et
        de la librairie. (SQLSTATE YE002)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-TOO-MANY-ARGUMENTS"><span class="term">-201 (<code class="symbol">ECPG_TOO_MANY_ARGUMENTS</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-TOO-MANY-ARGUMENTS" class="id_link">#</a></dt><dd><p>
        Cela signifie que la commande a spécifié plus de variables
        hôte que la commande n'en attendait. (SQLSTATE 07001 or 07002)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-TOO-FEW-ARGUMENTS"><span class="term">-202 (<code class="symbol">ECPG_TOO_FEW_ARGUMENTS</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-TOO-FEW-ARGUMENTS" class="id_link">#</a></dt><dd><p>
        Cela signifie que la commande a spécifié moins de variables
        hôtes que la commande n'en attendait.  (SQLSTATE 07001 or 07002)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-TOO-MANY-MATCHES"><span class="term">-203 (<code class="symbol">ECPG_TOO_MANY_MATCHES</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-TOO-MANY-MATCHES" class="id_link">#</a></dt><dd><p>
        Cela signifie que la requête a retourné pluiseurs enregistrements
        mais que l'ordre n'était capable d'en recevoir qu'un (par exemple
        parce que les variables spécifiées ne sont pas des tableaux.
        (SQLSTATE 21000)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-INT-FORMAT"><span class="term">-204 (<code class="symbol">ECPG_INT_FORMAT</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-INT-FORMAT" class="id_link">#</a></dt><dd><p>
        La variable hôte est du type <code class="type">int</code> et la donnée dans
        la base de données est d'un type différent et contient une valeur
        qui ne peut pas être interprétée comme un <code class="type">int</code>.
        La librairie utilise <code class="function">strtol()</code> pour cette
        conversion.  (SQLSTATE 42804).
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-UINT-FORMAT"><span class="term">-205 (<code class="symbol">ECPG_UINT_FORMAT</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-UINT-FORMAT" class="id_link">#</a></dt><dd><p>
        La variable hôte est du type <code class="type">unsigned int</code> et la donnée dans
        la base de données est d'un type différent et contient une valeur
        qui ne peut pas être interprétée comme un <code class="type">unsigned int</code>.
        La librairie utilise <code class="function">strtoul()</code> pour cette
        conversion.  (SQLSTATE 42804).
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-FLOAT-FORMAT"><span class="term">-206 (<code class="symbol">ECPG_FLOAT_FORMAT</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-FLOAT-FORMAT" class="id_link">#</a></dt><dd><p>
        La variable hôte est du type <code class="type">float</code> et la donnée dans
        la base de données est d'un type différent et contient une valeur
        qui ne peut pas être interprétée comme un <code class="type">float</code>.
        La librairie utilise <code class="function">strtod()</code> pour cette
        conversion.  (SQLSTATE 42804).
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-NUMERIC-FORMAT"><span class="term">-207 (<code class="symbol">ECPG_NUMERIC_FORMAT</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-NUMERIC-FORMAT" class="id_link">#</a></dt><dd><p>
        La variable hôte est du type <code class="type">numeric</code> et la donnée dans
        la base de données est d'un type différent et contient une valeur
        qui ne peut pas être interprétée comme un <code class="type">numeric</code>.
        (SQLSTATE 42804).
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-INTERVAL-FORMAT"><span class="term">-208 (<code class="symbol">ECPG_INTERVAL_FORMAT</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-INTERVAL-FORMAT" class="id_link">#</a></dt><dd><p>
        La variable hôte est du type <code class="type">interval</code> et la donnée dans
        la base de données est d'un type différent et contient une valeur
        qui ne peut pas être interprétée comme un <code class="type">interval</code>.
        (SQLSTATE 42804).
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-DATE-FORMAT"><span class="term">-209 (<code class="symbol">ECPG_DATE_FORMAT</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-DATE-FORMAT" class="id_link">#</a></dt><dd><p>
        La variable hôte est du type <code class="type">date</code> et la donnée dans
        la base de données est d'un type différent et contient une valeur
        qui ne peut pas être interprétée comme un <code class="type">date</code>.
        (SQLSTATE 42804).
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-TIMESTAMP-FORMAT"><span class="term">-210 (<code class="symbol">ECPG_TIMESTAMP_FORMAT</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-TIMESTAMP-FORMAT" class="id_link">#</a></dt><dd><p>
        La variable hôte est du type <code class="type">timestamp</code> et la donnée dans
        la base de données est d'un type différent et contient une valeur
        qui ne peut pas être interprétée comme un <code class="type">timestamp</code>.
        (SQLSTATE 42804).
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-CONVERT-BOOL"><span class="term">-211 (<code class="symbol">ECPG_CONVERT_BOOL</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-CONVERT-BOOL" class="id_link">#</a></dt><dd><p>
        Cela signifie que la variable hôte est de type <code class="type">bool</code>
        et que la donnée dans la base n'est ni <code class="literal">'t'</code> ni
        <code class="literal">'f'</code>.  (SQLSTATE 42804)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-EMPTY"><span class="term">-212 (<code class="symbol">ECPG_EMPTY</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-EMPTY" class="id_link">#</a></dt><dd><p>
        L'ordre envoyé au serveur <span class="productname">PostgreSQL</span>
        était vide.  (Cela ne peut normalement pas arriver dans un
        programme SQL embarqué, cela pourrait donc laisser supposer
        une erreur interne.)  (SQLSTATE YE002)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-MISSING-INDICATOR"><span class="term">-213 (<code class="symbol">ECPG_MISSING_INDICATOR</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-MISSING-INDICATOR" class="id_link">#</a></dt><dd><p>
        Une valeur null a été retournée et aucune variable d'indicateur
        null n'a été fournie. (SQLSTATE 22002)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-NO-ARRAY"><span class="term">-214 (<code class="symbol">ECPG_NO_ARRAY</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-NO-ARRAY" class="id_link">#</a></dt><dd><p>
        Une variable ordinaire a été utilisée à un endroit qui
        nécessite un tableau. (SQLSTATE 42804)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-DATA-NOT-ARRAY"><span class="term">-215 (<code class="symbol">ECPG_DATA_NOT_ARRAY</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-DATA-NOT-ARRAY" class="id_link">#</a></dt><dd><p>
        La base a retourné une variable ordinaire à un endroir
        qui nécessite une variable de tableau.  (SQLSTATE 42804)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-ARRAY-INSERT"><span class="term">-216 (<code class="symbol">ECPG_ARRAY_INSERT</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-ARRAY-INSERT" class="id_link">#</a></dt><dd><p>
        La valeur n'a pas pu être insérée dans le tableau. (SQLSTATE 42804)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-NO-CONN"><span class="term">-220 (<code class="symbol">ECPG_NO_CONN</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-NO-CONN" class="id_link">#</a></dt><dd><p>
        Le programme a essayé d'utiliser une connexion qui n'existe pas.
        (SQLSTATE 08003)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-NOT-CONN"><span class="term">-221 (<code class="symbol">ECPG_NOT_CONN</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-NOT-CONN" class="id_link">#</a></dt><dd><p>
        Le programme a essayé d'utiliser une connexion qui existe mais
        n'est pas ouverte.  (C'est une erreur interne.)  (SQLSTATE YE002)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-INVALID-STMT"><span class="term">-230 (<code class="symbol">ECPG_INVALID_STMT</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-INVALID-STMT" class="id_link">#</a></dt><dd><p>
        L'ordre que vous essayez d'exécuter n'a pas été préparé.
        (SQLSTATE 26000)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-INFORMIX-DUPLICATE-KEY"><span class="term">-239 (<code class="symbol">ECPG_INFORMIX_DUPLICATE_KEY</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-INFORMIX-DUPLICATE-KEY" class="id_link">#</a></dt><dd><p>
        Erreur de clé en doublon, violation de contrainte unique (mode
        de compatibilité Informix).  (SQLSTATE 23505)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-UNKNOWN-DESCRIPTOR"><span class="term">-240 (<code class="symbol">ECPG_UNKNOWN_DESCRIPTOR</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-UNKNOWN-DESCRIPTOR" class="id_link">#</a></dt><dd><p>
        Le descripteur spécifié n'a pas été trouvé. L'ordre que vous essayez
        d'utiliser n'a pas été préparé.  (SQLSTATE 33000)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-INVALID-DESCRIPTOR-INDEX"><span class="term">-241 (<code class="symbol">ECPG_INVALID_DESCRIPTOR_INDEX</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-INVALID-DESCRIPTOR-INDEX" class="id_link">#</a></dt><dd><p>
        L'index de descripteur spécifié était hors de portée.
        (SQLSTATE 07009)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-UNKNOWN-DESCRIPTOR-ITEM"><span class="term">-242 (<code class="symbol">ECPG_UNKNOWN_DESCRIPTOR_ITEM</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-UNKNOWN-DESCRIPTOR-ITEM" class="id_link">#</a></dt><dd><p>
        Un objet de descripteur invalide a été demandé.  (C'est une erreur
        interne.)  (SQLSTATE YE002)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-VAR-NOT-NUMERIC"><span class="term">-243 (<code class="symbol">ECPG_VAR_NOT_NUMERIC</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-VAR-NOT-NUMERIC" class="id_link">#</a></dt><dd><p>
        Durant l'exécution d'un ordre dynamique, la base a retourné
        une valeur numeric et la variable hôte n'était pas numeric.
        (SQLSTATE 07006)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-VAR-NOT-CHAR"><span class="term">-244 (<code class="symbol">ECPG_VAR_NOT_CHAR</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-VAR-NOT-CHAR" class="id_link">#</a></dt><dd><p>
        Durant l'exécution d'un ordre dynamique, la base a retourné
        une valeur non numeric et la variable hôte était numeric.
        (SQLSTATE 07006)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-INFORMIX-SUBSELECT-NOT-ONE"><span class="term">-284 (<code class="symbol">ECPG_INFORMIX_SUBSELECT_NOT_ONE</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-INFORMIX-SUBSELECT-NOT-ONE" class="id_link">#</a></dt><dd><p>
        Un résultat de la sous-requête n'était pas un enregistrement seul
        (mode de compatibilité Informix).  (SQLSTATE 21000)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-PGSQL"><span class="term">-400 (<code class="symbol">ECPG_PGSQL</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-PGSQL" class="id_link">#</a></dt><dd><p>
        Une erreur causée par le serveur <span class="productname">PostgreSQL</span>.
        Le message contient le message d'erreur du serveur
        <span class="productname">PostgreSQL</span>.
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-TRANS"><span class="term">-401 (<code class="symbol">ECPG_TRANS</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-TRANS" class="id_link">#</a></dt><dd><p>
        Le serveur <span class="productname">PostgreSQL</span> a signalé que
        nous ne pouvons pas démarrer, valider ou annuler la transaction.
        (SQLSTATE 08007)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-CONNECT"><span class="term">-402 (<code class="symbol">ECPG_CONNECT</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-CONNECT" class="id_link">#</a></dt><dd><p>
        La tentative de connexion à la base n'a pas réussi.
        (SQLSTATE 08001)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-DUPLICATE-KEY"><span class="term">-403 (<code class="symbol">ECPG_DUPLICATE_KEY</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-DUPLICATE-KEY" class="id_link">#</a></dt><dd><p>
        Erreur de clé dupliquée, violation d'une contrainte unique.  (SQLSTATE
        23505)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-SUBSELECT-NOT-ONE"><span class="term">-404 (<code class="symbol">ECPG_SUBSELECT_NOT_ONE</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-SUBSELECT-NOT-ONE" class="id_link">#</a></dt><dd><p>
        Un résultat de la sous-requête n'est pas un enregistrement unique.  (SQLSTATE 21000)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-WARNING-UNKNOWN-PORTAL"><span class="term">-602 (<code class="symbol">ECPG_WARNING_UNKNOWN_PORTAL</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-WARNING-UNKNOWN-PORTAL" class="id_link">#</a></dt><dd><p>
        Un nom de curseur invalide a été spécifié.  (SQLSTATE 34000)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-WARNING-IN-TRANSACTION"><span class="term">-603 (<code class="symbol">ECPG_WARNING_IN_TRANSACTION</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-WARNING-IN-TRANSACTION" class="id_link">#</a></dt><dd><p>
        Transaction en cours.  (SQLSTATE 25001)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-WARNING-NO-TRANSACTION"><span class="term">-604 (<code class="symbol">ECPG_WARNING_NO_TRANSACTION</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-WARNING-NO-TRANSACTION" class="id_link">#</a></dt><dd><p>
        Il n'y a pas de transaction active (en cours).  (SQLSTATE 25P01)
       </p></dd><dt id="ECPG-SQLSTATE-SQLCODE-ECPG-WARNING-PORTAL-EXISTS"><span class="term">-605 (<code class="symbol">ECPG_WARNING_PORTAL_EXISTS</code>)</span> <a href="#ECPG-SQLSTATE-SQLCODE-ECPG-WARNING-PORTAL-EXISTS" class="id_link">#</a></dt><dd><p>
        Un nom de curseur existant a été spécifié.  (SQLSTATE 42P03)
       </p></dd></dl></div><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ecpg-descriptors.html" title="36.7. Utiliser les Zones de Descripteur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.7. Utiliser les Zones de Descripteur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/ecpg-errors.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ecpg-preproc.html" title="36.9. Directives de Préprocesseur">36.9. Directives de Préprocesseur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/ecpg-errors.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ecpg.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
