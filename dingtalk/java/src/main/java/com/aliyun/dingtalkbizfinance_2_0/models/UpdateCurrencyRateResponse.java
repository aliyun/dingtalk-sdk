// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class UpdateCurrencyRateResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public UpdateCurrencyRateResponseBody body;

    public static UpdateCurrencyRateResponse build(java.util.Map<String, ?> map) throws Exception {
        UpdateCurrencyRateResponse self = new UpdateCurrencyRateResponse();
        return TeaModel.build(map, self);
    }

    public UpdateCurrencyRateResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public UpdateCurrencyRateResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public UpdateCurrencyRateResponse setBody(UpdateCurrencyRateResponseBody body) {
        this.body = body;
        return this;
    }
    public UpdateCurrencyRateResponseBody getBody() {
        return this.body;
    }

}
