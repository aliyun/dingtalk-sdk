// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkbizfinance_2_0.Models
{
    public class BatchQueryPaymentStatusForLinkResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public BatchQueryPaymentStatusForLinkResponseBodyResult Result { get; set; }
        public class BatchQueryPaymentStatusForLinkResponseBodyResult : TeaModel {
            [NameInMap("corpId")]
            [Validation(Required=false)]
            public string CorpId { get; set; }

            [NameInMap("instanceId")]
            [Validation(Required=false)]
            public string InstanceId { get; set; }

            [NameInMap("mainOrderNo")]
            [Validation(Required=false)]
            public string MainOrderNo { get; set; }

            [NameInMap("mainOrderStatus")]
            [Validation(Required=false)]
            public string MainOrderStatus { get; set; }

            [NameInMap("subOrderList")]
            [Validation(Required=false)]
            public List<BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList> SubOrderList { get; set; }
            public class BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList : TeaModel {
                [NameInMap("amount")]
                [Validation(Required=false)]
                public string Amount { get; set; }

                [NameInMap("corpId")]
                [Validation(Required=false)]
                public string CorpId { get; set; }

                [NameInMap("instanceId")]
                [Validation(Required=false)]
                public string InstanceId { get; set; }

                [NameInMap("orderNo")]
                [Validation(Required=false)]
                public string OrderNo { get; set; }

                [NameInMap("payeeAccountInfo")]
                [Validation(Required=false)]
                public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfo PayeeAccountInfo { get; set; }
                public class BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfo : TeaModel {
                    [NameInMap("bankOpenDTO")]
                    [Validation(Required=false)]
                    public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO BankOpenDTO { get; set; }
                    public class BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO : TeaModel {
                        [NameInMap("accountName")]
                        [Validation(Required=false)]
                        public string AccountName { get; set; }

                        [NameInMap("bankBranchCode")]
                        [Validation(Required=false)]
                        public string BankBranchCode { get; set; }

                        [NameInMap("bankCardNo")]
                        [Validation(Required=false)]
                        public string BankCardNo { get; set; }

                        [NameInMap("bankName")]
                        [Validation(Required=false)]
                        public string BankName { get; set; }

                        [NameInMap("type")]
                        [Validation(Required=false)]
                        public string Type { get; set; }

                    }

                }

                [NameInMap("payerAccountInfo")]
                [Validation(Required=false)]
                public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo PayerAccountInfo { get; set; }
                public class BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo : TeaModel {
                    [NameInMap("accountType")]
                    [Validation(Required=false)]
                    public string AccountType { get; set; }

                    [NameInMap("bankOpenDTO")]
                    [Validation(Required=false)]
                    public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO BankOpenDTO { get; set; }
                    public class BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO : TeaModel {
                        [NameInMap("accountName")]
                        [Validation(Required=false)]
                        public string AccountName { get; set; }

                        [NameInMap("bankBranchCode")]
                        [Validation(Required=false)]
                        public string BankBranchCode { get; set; }

                        [NameInMap("bankBranchName")]
                        [Validation(Required=false)]
                        public string BankBranchName { get; set; }

                        [NameInMap("bankCardNo")]
                        [Validation(Required=false)]
                        public string BankCardNo { get; set; }

                        [NameInMap("bankCode")]
                        [Validation(Required=false)]
                        public string BankCode { get; set; }

                        [NameInMap("bankName")]
                        [Validation(Required=false)]
                        public string BankName { get; set; }

                        [NameInMap("type")]
                        [Validation(Required=false)]
                        public string Type { get; set; }

                    }

                }

                [NameInMap("paymentStatus")]
                [Validation(Required=false)]
                public string PaymentStatus { get; set; }

                [NameInMap("remark")]
                [Validation(Required=false)]
                public string Remark { get; set; }

                [NameInMap("source")]
                [Validation(Required=false)]
                public string Source { get; set; }

                [NameInMap("subOutBizNo")]
                [Validation(Required=false)]
                public string SubOutBizNo { get; set; }

            }

        }

        [NameInMap("success")]
        [Validation(Required=false)]
        public bool? Success { get; set; }

    }

}
