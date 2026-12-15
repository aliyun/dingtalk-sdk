<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplatesResponseBody\result\data;

use AlibabaCloud\Tea\Model;

class list_ extends Model
{
    /**
     * @description 模板所属主体 ID。
     *
     * @var string
     */
    public $companyId;

    /**
     * @description 模板所属主体名称。
     *
     * @var string
     */
    public $companyName;

    /**
     * @description 专属外部数据源类型，无时为空。
     *
     * @var string
     */
    public $externalDataSourceType;

    /**
     * @description 实际文件来源类型。
     *
     * @var string
     */
    public $fileSourceType;

    /**
     * @description 模板 ID。
     *
     * @var string
     */
    public $templateId;

    /**
     * @description 模板名称。
     *
     * @var string
     */
    public $templateName;

    /**
     * @description 模板实际状态。
     *
     * @var string
     */
    public $templateStatus;

    /**
     * @description 当前发布版本 ID，无发布版本时为空。
     *
     * @var string
     */
    public $versionId;
    protected $_name = [
        'companyId' => 'companyId',
        'companyName' => 'companyName',
        'externalDataSourceType' => 'externalDataSourceType',
        'fileSourceType' => 'fileSourceType',
        'templateId' => 'templateId',
        'templateName' => 'templateName',
        'templateStatus' => 'templateStatus',
        'versionId' => 'versionId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->companyId) {
            $res['companyId'] = $this->companyId;
        }
        if (null !== $this->companyName) {
            $res['companyName'] = $this->companyName;
        }
        if (null !== $this->externalDataSourceType) {
            $res['externalDataSourceType'] = $this->externalDataSourceType;
        }
        if (null !== $this->fileSourceType) {
            $res['fileSourceType'] = $this->fileSourceType;
        }
        if (null !== $this->templateId) {
            $res['templateId'] = $this->templateId;
        }
        if (null !== $this->templateName) {
            $res['templateName'] = $this->templateName;
        }
        if (null !== $this->templateStatus) {
            $res['templateStatus'] = $this->templateStatus;
        }
        if (null !== $this->versionId) {
            $res['versionId'] = $this->versionId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return list_
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['companyId'])) {
            $model->companyId = $map['companyId'];
        }
        if (isset($map['companyName'])) {
            $model->companyName = $map['companyName'];
        }
        if (isset($map['externalDataSourceType'])) {
            $model->externalDataSourceType = $map['externalDataSourceType'];
        }
        if (isset($map['fileSourceType'])) {
            $model->fileSourceType = $map['fileSourceType'];
        }
        if (isset($map['templateId'])) {
            $model->templateId = $map['templateId'];
        }
        if (isset($map['templateName'])) {
            $model->templateName = $map['templateName'];
        }
        if (isset($map['templateStatus'])) {
            $model->templateStatus = $map['templateStatus'];
        }
        if (isset($map['versionId'])) {
            $model->versionId = $map['versionId'];
        }

        return $model;
    }
}
