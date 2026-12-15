// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class CreateMinutesByUploadFileRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("bizId")
    public String bizId;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>lJcRnm39OsU4jlFVmRGXXXXX</p>
     */
    @NameInMap("creatorId")
    public String creatorId;

    @NameInMap("customPrompt")
    public String customPrompt;

    /**
     * <strong>example:</strong>
     * <p>true</p>
     */
    @NameInMap("enablePushCard")
    public Boolean enablePushCard;

    /**
     * <strong>example:</strong>
     * <p>false</p>
     */
    @NameInMap("hiddenMinutes")
    public Boolean hiddenMinutes;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p><a href="https://media.source/audiotominutes.ogg">https://media.source/audiotominutes.ogg</a></p>
     */
    @NameInMap("mediaFileUrl")
    public String mediaFileUrl;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>audio</p>
     */
    @NameInMap("mediaType")
    public String mediaType;

    /**
     * <strong>example:</strong>
     * <p>visual-summary</p>
     */
    @NameInMap("summaryTemplateId")
    public String summaryTemplateId;

    /**
     * <strong>example:</strong>
     * <p>0</p>
     */
    @NameInMap("summaryTemplateType")
    public String summaryTemplateType;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>11-20 录音</p>
     */
    @NameInMap("title")
    public String title;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>lJcRnm39OsU4jlFVmRGXXXXX</p>
     */
    @NameInMap("unionId")
    public String unionId;

    public static CreateMinutesByUploadFileRequest build(java.util.Map<String, ?> map) throws Exception {
        CreateMinutesByUploadFileRequest self = new CreateMinutesByUploadFileRequest();
        return TeaModel.build(map, self);
    }

    public CreateMinutesByUploadFileRequest setBizId(String bizId) {
        this.bizId = bizId;
        return this;
    }
    public String getBizId() {
        return this.bizId;
    }

    public CreateMinutesByUploadFileRequest setCreatorId(String creatorId) {
        this.creatorId = creatorId;
        return this;
    }
    public String getCreatorId() {
        return this.creatorId;
    }

    public CreateMinutesByUploadFileRequest setCustomPrompt(String customPrompt) {
        this.customPrompt = customPrompt;
        return this;
    }
    public String getCustomPrompt() {
        return this.customPrompt;
    }

    public CreateMinutesByUploadFileRequest setEnablePushCard(Boolean enablePushCard) {
        this.enablePushCard = enablePushCard;
        return this;
    }
    public Boolean getEnablePushCard() {
        return this.enablePushCard;
    }

    public CreateMinutesByUploadFileRequest setHiddenMinutes(Boolean hiddenMinutes) {
        this.hiddenMinutes = hiddenMinutes;
        return this;
    }
    public Boolean getHiddenMinutes() {
        return this.hiddenMinutes;
    }

    public CreateMinutesByUploadFileRequest setMediaFileUrl(String mediaFileUrl) {
        this.mediaFileUrl = mediaFileUrl;
        return this;
    }
    public String getMediaFileUrl() {
        return this.mediaFileUrl;
    }

    public CreateMinutesByUploadFileRequest setMediaType(String mediaType) {
        this.mediaType = mediaType;
        return this;
    }
    public String getMediaType() {
        return this.mediaType;
    }

    public CreateMinutesByUploadFileRequest setSummaryTemplateId(String summaryTemplateId) {
        this.summaryTemplateId = summaryTemplateId;
        return this;
    }
    public String getSummaryTemplateId() {
        return this.summaryTemplateId;
    }

    public CreateMinutesByUploadFileRequest setSummaryTemplateType(String summaryTemplateType) {
        this.summaryTemplateType = summaryTemplateType;
        return this;
    }
    public String getSummaryTemplateType() {
        return this.summaryTemplateType;
    }

    public CreateMinutesByUploadFileRequest setTitle(String title) {
        this.title = title;
        return this;
    }
    public String getTitle() {
        return this.title;
    }

    public CreateMinutesByUploadFileRequest setUnionId(String unionId) {
        this.unionId = unionId;
        return this;
    }
    public String getUnionId() {
        return this.unionId;
    }

}
