// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkbizfinance_2_0.Models
{
    public class CreateBatchPaymentWaitPayOrderRequest : TeaModel {
        /// <summary>
        /// <b>Example:</b>
        /// <para>dingxxx</para>
        /// </summary>
        [NameInMap("orgId")]
        [Validation(Required=false)]
        public string OrgId { get; set; }

        /// <summary>
        /// <b>Example:</b>
        /// <para>xxabc</para>
        /// </summary>
        [NameInMap("outBizNo")]
        [Validation(Required=false)]
        public string OutBizNo { get; set; }

        [NameInMap("payerAccountDTO")]
        [Validation(Required=false)]
        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO PayerAccountDTO { get; set; }
        public class CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO : TeaModel {
            [NameInMap("accountType")]
            [Validation(Required=false)]
            public string AccountType { get; set; }

            [NameInMap("bankOpenDTO")]
            [Validation(Required=false)]
            public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO BankOpenDTO { get; set; }
            public class CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO : TeaModel {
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

            [NameInMap("enterpriseAccountCode")]
            [Validation(Required=false)]
            public string EnterpriseAccountCode { get; set; }

        }

        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("paymentDetailList")]
        [Validation(Required=false)]
        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailList PaymentDetailList { get; set; }
        public class CreateBatchPaymentWaitPayOrderRequestPaymentDetailList : TeaModel {
            [NameInMap("amount")]
            [Validation(Required=false)]
            public string Amount { get; set; }

            [NameInMap("payeeAccountDTO")]
            [Validation(Required=false)]
            public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTO PayeeAccountDTO { get; set; }
            public class CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTO : TeaModel {
                [NameInMap("bankOpenDTO")]
                [Validation(Required=false)]
                public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO BankOpenDTO { get; set; }
                public class CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO : TeaModel {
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

            [NameInMap("remark")]
            [Validation(Required=false)]
            public string Remark { get; set; }

            [NameInMap("subOutBizNo")]
            [Validation(Required=false)]
            public string SubOutBizNo { get; set; }

            [NameInMap("usage")]
            [Validation(Required=false)]
            public string Usage { get; set; }

        }

        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("paymentOrderTitle")]
        [Validation(Required=false)]
        public string PaymentOrderTitle { get; set; }

        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("paymentUserId")]
        [Validation(Required=false)]
        public string PaymentUserId { get; set; }

        [NameInMap("remark")]
        [Validation(Required=false)]
        public string Remark { get; set; }

        [NameInMap("usage")]
        [Validation(Required=false)]
        public string Usage { get; set; }

        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("userId")]
        [Validation(Required=false)]
        public string UserId { get; set; }

    }

}
