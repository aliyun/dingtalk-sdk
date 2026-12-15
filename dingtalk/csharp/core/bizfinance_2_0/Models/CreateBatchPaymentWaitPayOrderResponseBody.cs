// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkbizfinance_2_0.Models
{
    public class CreateBatchPaymentWaitPayOrderResponseBody : TeaModel {
        [NameInMap("errorCode")]
        [Validation(Required=false)]
        public string ErrorCode { get; set; }

        [NameInMap("errorMsg")]
        [Validation(Required=false)]
        public string ErrorMsg { get; set; }

        [NameInMap("result")]
        [Validation(Required=false)]
        public CreateBatchPaymentWaitPayOrderResponseBodyResult Result { get; set; }
        public class CreateBatchPaymentWaitPayOrderResponseBodyResult : TeaModel {
            [NameInMap("amount")]
            [Validation(Required=false)]
            public string Amount { get; set; }

            [NameInMap("orderNo")]
            [Validation(Required=false)]
            public string OrderNo { get; set; }

            [NameInMap("outBizNo")]
            [Validation(Required=false)]
            public string OutBizNo { get; set; }

            [NameInMap("status")]
            [Validation(Required=false)]
            public string Status { get; set; }

            [NameInMap("subOrderList")]
            [Validation(Required=false)]
            public List<CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList> SubOrderList { get; set; }
            public class CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList : TeaModel {
                [NameInMap("amount")]
                [Validation(Required=false)]
                public string Amount { get; set; }

                [NameInMap("orderNo")]
                [Validation(Required=false)]
                public string OrderNo { get; set; }

                [NameInMap("status")]
                [Validation(Required=false)]
                public string Status { get; set; }

                [NameInMap("subOutBizNo")]
                [Validation(Required=false)]
                public string SubOutBizNo { get; set; }

            }

            [NameInMap("totalCount")]
            [Validation(Required=false)]
            public long? TotalCount { get; set; }

        }

        [NameInMap("success")]
        [Validation(Required=false)]
        public bool? Success { get; set; }

    }

}
