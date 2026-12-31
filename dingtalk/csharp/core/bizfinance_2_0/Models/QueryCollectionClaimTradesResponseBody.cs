// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkbizfinance_2_0.Models
{
    public class QueryCollectionClaimTradesResponseBody : TeaModel {
        [NameInMap("claimTrades")]
        [Validation(Required=false)]
        public List<QueryCollectionClaimTradesResponseBodyClaimTrades> ClaimTrades { get; set; }
        public class QueryCollectionClaimTradesResponseBodyClaimTrades : TeaModel {
            [NameInMap("claimAmount")]
            [Validation(Required=false)]
            public string ClaimAmount { get; set; }

            [NameInMap("detailId")]
            [Validation(Required=false)]
            public string DetailId { get; set; }

            [NameInMap("receiptId")]
            [Validation(Required=false)]
            public string ReceiptId { get; set; }

            [NameInMap("verificationId")]
            [Validation(Required=false)]
            public string VerificationId { get; set; }

        }

    }

}
