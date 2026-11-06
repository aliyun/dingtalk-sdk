// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkbizfinance_2_0.Models
{
    public class QueryPaymentBenefitClientIdResponseBody : TeaModel {
        [NameInMap("arguments")]
        [Validation(Required=false)]
        public string Arguments { get; set; }

        [NameInMap("errorCode")]
        [Validation(Required=false)]
        public string ErrorCode { get; set; }

        [NameInMap("errorMsg")]
        [Validation(Required=false)]
        public string ErrorMsg { get; set; }

        [NameInMap("result")]
        [Validation(Required=false)]
        public QueryPaymentBenefitClientIdResponseBodyResult Result { get; set; }
        public class QueryPaymentBenefitClientIdResponseBodyResult : TeaModel {
            [NameInMap("companyEnableCount")]
            [Validation(Required=false)]
            public long? CompanyEnableCount { get; set; }

            [NameInMap("companyPayEnableCount")]
            [Validation(Required=false)]
            public long? CompanyPayEnableCount { get; set; }

            [NameInMap("companyPayUsedCount")]
            [Validation(Required=false)]
            public long? CompanyPayUsedCount { get; set; }

            [NameInMap("companyUsedCount")]
            [Validation(Required=false)]
            public long? CompanyUsedCount { get; set; }

            [NameInMap("personEnableCount")]
            [Validation(Required=false)]
            public long? PersonEnableCount { get; set; }

            [NameInMap("personUsedCount")]
            [Validation(Required=false)]
            public long? PersonUsedCount { get; set; }

            [NameInMap("personalPayEnableCount")]
            [Validation(Required=false)]
            public long? PersonalPayEnableCount { get; set; }

            [NameInMap("personalPayUsedCount")]
            [Validation(Required=false)]
            public long? PersonalPayUsedCount { get; set; }

        }

        [NameInMap("success")]
        [Validation(Required=false)]
        public bool? Success { get; set; }

    }

}
