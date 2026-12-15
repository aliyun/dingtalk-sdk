// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class CreateBatchPaymentWaitPayOrderResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public CreateBatchPaymentWaitPayOrderResponseBody body;

    public static CreateBatchPaymentWaitPayOrderResponse build(java.util.Map<String, ?> map) throws Exception {
        CreateBatchPaymentWaitPayOrderResponse self = new CreateBatchPaymentWaitPayOrderResponse();
        return TeaModel.build(map, self);
    }

    public CreateBatchPaymentWaitPayOrderResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public CreateBatchPaymentWaitPayOrderResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public CreateBatchPaymentWaitPayOrderResponse setBody(CreateBatchPaymentWaitPayOrderResponseBody body) {
        this.body = body;
        return this;
    }
    public CreateBatchPaymentWaitPayOrderResponseBody getBody() {
        return this.body;
    }

}
