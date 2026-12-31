// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class QueryCollectionClaimTradesResponseBody extends TeaModel {
    @NameInMap("claimTrades")
    public java.util.List<QueryCollectionClaimTradesResponseBodyClaimTrades> claimTrades;

    public static QueryCollectionClaimTradesResponseBody build(java.util.Map<String, ?> map) throws Exception {
        QueryCollectionClaimTradesResponseBody self = new QueryCollectionClaimTradesResponseBody();
        return TeaModel.build(map, self);
    }

    public QueryCollectionClaimTradesResponseBody setClaimTrades(java.util.List<QueryCollectionClaimTradesResponseBodyClaimTrades> claimTrades) {
        this.claimTrades = claimTrades;
        return this;
    }
    public java.util.List<QueryCollectionClaimTradesResponseBodyClaimTrades> getClaimTrades() {
        return this.claimTrades;
    }

    public static class QueryCollectionClaimTradesResponseBodyClaimTrades extends TeaModel {
        @NameInMap("claimAmount")
        public String claimAmount;

        @NameInMap("detailId")
        public String detailId;

        @NameInMap("receiptId")
        public String receiptId;

        @NameInMap("verificationId")
        public String verificationId;

        public static QueryCollectionClaimTradesResponseBodyClaimTrades build(java.util.Map<String, ?> map) throws Exception {
            QueryCollectionClaimTradesResponseBodyClaimTrades self = new QueryCollectionClaimTradesResponseBodyClaimTrades();
            return TeaModel.build(map, self);
        }

        public QueryCollectionClaimTradesResponseBodyClaimTrades setClaimAmount(String claimAmount) {
            this.claimAmount = claimAmount;
            return this;
        }
        public String getClaimAmount() {
            return this.claimAmount;
        }

        public QueryCollectionClaimTradesResponseBodyClaimTrades setDetailId(String detailId) {
            this.detailId = detailId;
            return this;
        }
        public String getDetailId() {
            return this.detailId;
        }

        public QueryCollectionClaimTradesResponseBodyClaimTrades setReceiptId(String receiptId) {
            this.receiptId = receiptId;
            return this;
        }
        public String getReceiptId() {
            return this.receiptId;
        }

        public QueryCollectionClaimTradesResponseBodyClaimTrades setVerificationId(String verificationId) {
            this.verificationId = verificationId;
            return this;
        }
        public String getVerificationId() {
            return this.verificationId;
        }

    }

}
